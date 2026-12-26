#!/usr/bin/env python3
"""Check role start/end dates against the legal term rules in term-rules.yml.

    uv run python .claude/skills/data-review/check_terms.py BASE [SCOPE ...] [--all]

Checks the roles the working tree adds or edits relative to BASE (--all: every role in
scope). For each date it computes the rule's date for nearby election years and reports
the closest one. Tab-separated output: file, person, role, field, value, verdict,
expected, rule.

SKILL.md section 3 explains each verdict. A deleted role (BASE has it, the working tree
doesn't, including every role of a deleted file) gets one row, with its dates in `value`
and the surviving role that still records that service in `expected`, prefixed with its
file when that is another one.
"""

import argparse
import calendar
import datetime as dt
import functools
import re
import sys
from pathlib import Path

import yaml
from check_duplicate_people import normalize, person_files
from extract_claims import changed_files, pair, role_state
from extract_claims import load as read
from openstates import metadata

load = functools.cache(read)  # nothing here changes a file or a loaded record
RULES = Path(__file__).with_name("term-rules.yml")
DOW: dict[str, int] = {d.lower(): i for i, d in enumerate(calendar.day_abbr)}
MON: dict[str, int] = {calendar.month_abbr[i].lower(): i for i in range(1, 13)}
NO_DATE = ("oath", "certification", "varies")  # rules that give no fixed date
LEGISLATIVE = {"upper", "lower", "legislature"}
NEAR = 21  # days: closer than this to a rule date but not on it = MISMATCH
NOVEMBER = 11
YEAR = 366  # days: a placeholder end further than this off is a merged role, not noise
SHARED = 60  # days: a seat shared for less than this is a handover, not a collision
LIST_WINDOW = 400  # days: a listed date further than this from a role date isn't judged


def nth_weekday(year, month, dow, n):
    first = dt.date(year, month, 1)
    return first + dt.timedelta(days=(dow - first.weekday()) % 7 + 7 * (n - 1))


def to_date(value):
    """A role date; a month- or year-only value reads as its first day."""
    value = str(value)
    return dt.date.fromisoformat(value + "-01" * (2 - value.count("-")))


def election(year):
    """General election: Tuesday after the first Monday in November."""
    return nth_weekday(year, NOVEMBER, DOW["mon"], 1) + dt.timedelta(days=1)


def anchor(text, ey):
    """Date for an anchor phrase, given the election year ey."""
    if text == "election":
        return election(ey)
    if m := re.fullmatch(r"(\d)(?:st|nd|rd|th) (\w{3}) of (\w{3})", text):
        month = MON[m[3]]
        return nth_weekday(ey + (month < NOVEMBER), month, DOW[m[2]], int(m[1]))
    if m := re.fullmatch(r"(\w{3}) (\d+)", text):
        month = MON[m[1]]
        return dt.date(ey + (month < NOVEMBER), month, int(m[2]))
    raise ValueError(f"unparseable rule anchor: {text!r}")  # noqa: TRY003


def rule_date(rule, ey):  # noqa: PLR0911 - one return per form
    """Term start for an election held in year ey; None when the rule isn't a date."""
    rule = rule.lower().strip()
    if rule in NO_DATE:
        return None
    if rule == "day after election":
        return election(ey) + dt.timedelta(days=1)
    if m := re.fullmatch(r"(\d+) days after election", rule):
        return election(ey) + dt.timedelta(days=int(m[1]))
    if m := re.fullmatch(r"(.+) not (\w{3})", rule):
        base = anchor(m[1], ey)
        return base + dt.timedelta(days=base.weekday() == DOW[m[2]])
    if m := re.fullmatch(r"(.+) min (.+)", rule):
        return max(anchor(m[1], ey), anchor(m[2], ey))
    if m := re.fullmatch(r"(\w{3}) after (.+)", rule):
        base = anchor(m[2], ey)
        return base + dt.timedelta(days=(DOW[m[1]] - base.weekday() - 1) % 7 + 1)
    return anchor(rule, ey)


def elects(entry, year):
    """Whether the office can have a general election in `year`."""
    return year % 2 == (entry.get("elections") == "odd")


def nearest(entry, key, day):
    """The date of the entry's `start` or `repo` rule that is closest to `day`."""
    rule = entry[key]
    if isinstance(rule, list):  # explicit dates, e.g. each session's convening day
        dates = [dt.date.fromisoformat(str(d)) for d in rule]
        dates = [d for d in dates if abs((d - day).days) < LIST_WINDOW]
    else:
        dates = [
            d
            for ey in range(day.year - 2, day.year + 2)
            if elects(entry, ey) and (d := rule_date(rule, ey))
        ]
    return min(dates, key=lambda d: abs((d - day).days), default=None)


def rule_for(rules, state, role_type):
    """Return (entry, kind) where kind is 'rule', 'appointed' or None."""
    st = rules.get(state) or {}
    if role_type in LEGISLATIVE:
        leg = st.get("legislature") or {}
        kind = "rule" if leg.get("start") else None
        return {**leg, **(leg.get(role_type) or {})}, kind
    ex = st.get("executive") or {}
    if role_type in (ex.get("appointed") or []):
        return ex, "appointed"
    office = (ex.get("offices") or {}).get(role_type)
    entry = {**ex, "previous": None, **office} if office else ex
    return entry, "rule" if entry.get("start") else None


def in_effect(entry, day):
    """The rule version in force on `day`.

    A `previous:` version whose `until` is later than `day` wins.
    """
    for old in sorted(entry.get("previous") or [], key=lambda o: str(o["until"])):
        if day < dt.date.fromisoformat(str(old["until"])):
            return {**entry, "repo": None, **old}
    return entry


def term_start(rules, state, role_type, year):
    """The date a term of this office starts in `year`, or None.

    The legal date. Where the law gives none, the repo's convention.
    """
    entry, kind = rule_for(rules, state, role_type)
    if kind != "rule":
        return None
    for version in [*(entry.get("previous") or []), entry]:
        rule = version["start"]
        if str(rule).lower() in NO_DATE:
            rule = version.get("repo") or "varies"
        if isinstance(rule, list):
            dates = [to_date(d) for d in rule]
        else:
            dates = [rule_date(rule, y) for y in (year - 1, year) if elects(entry, y)]
        for d in dates:
            in_force = d and in_effect(entry, d)["start"] == version["start"]
            if d and in_force and d.year == year:
                return d
    return None


def term_years(rules, state, role_type):
    """The length of one term, or 0 when the table doesn't say."""
    years = rule_for(rules, state, role_type)[0].get("term") or 0
    return years.get(role_type, 0) if isinstance(years, dict) else years


def too_long(rules, state, role_type, start, end):
    """The length of one term when start..end is longer than that, else 0."""
    years = term_years(rules, state, role_type)
    return years if years and (end - start).days > years * 365.25 + NEAR else 0


def verdict(entry, value, departure=False):
    """`departure`: an end_date with no later term of the same seat."""
    day = to_date(value)
    entry = in_effect(entry, day)
    for key, name in (("start", "ok"), ("repo", "repo-conv")):
        if entry.get(key) and nearest(entry, key, day) == day:
            return name, ""
    expected = nearest(entry, "start", day)
    if len(str(value)) < len("YYYY-MM-DD"):
        return "partial", expected.isoformat() if expected else ""
    if departure and not placeholder(value):
        return "departure", expected.isoformat() if expected else ""
    if expected is None:  # a list can end before this date
        return "no-rule" if isinstance(entry["start"], list) else "off-cycle", ""
    if abs((expected - day).days) < NEAR:
        return "MISMATCH", expected.isoformat()
    return "placeholder" if placeholder(value) else "off-cycle", ""


def label(role):
    return " ".join(str(role.get(k)) for k in ("type", "district") if role.get(k))


def seat(role):
    return role.get("type"), str(role.get("district") or ""), role.get("jurisdiction")


def span(role, pad=0):
    """(start, end), each open end as far off as dates go."""
    start = role.get("start_date")
    start = to_date(start) - dt.timedelta(days=pad) if start else dt.date.min
    end = role.get("end_date")
    end = to_date(end) + dt.timedelta(days=pad) if end else dt.date.max
    return start, end


def overlaps(a, b):
    (a0, a1), (b0, b1) = span(a), span(b)
    return a0 < b1 and b0 < a1


def overlap(role, roles):
    """Other roles that can't be held along with `role` whose span overlaps it.

    Those of the same type, and both chambers of one legislature.
    """
    return [
        r
        for r in roles
        if r is not role
        and r.get("start_date")
        and role.get("start_date")
        and r.get("jurisdiction") == role.get("jurisdiction")
        and (r["type"] == role["type"] or {r["type"], role["type"]} <= LEGISLATIVE)
        and overlaps(r, role)
    ]


def days_shared(a, b):
    """Days two roles overlap; a role without start_date runs from the beginning."""
    (a0, a1), (b0, b1) = span(a), span(b)
    return (min(a1, b1) - max(a0, b0)).days


@functools.cache
def seat_holders(state):
    """{seat: [(path, role)]} for every dated role in the state's person files."""
    index = {}
    for path in map(str, person_files(Path("data"), state)):
        for role in load(None, path).get("roles") or []:
            if role.get("start_date"):
                index.setdefault(seat(role), []).append((path, role))
    return index


def single_member(rules, state, role):
    """Whether the role's district is known to elect one member.

    openstates metadata has today's map only, so a chamber with any multi-member
    district today (NH, MD, VT...), or with `multi_member_until` in the rules table
    later than the role's end (WV before 2022), isn't checked.
    """
    leg = (rules.get(state) or {}).get("legislature") or {}
    until = leg.get("multi_member_until")
    end = role.get("end_date")
    if until and (not end or to_date(end) <= to_date(until)):
        return False
    try:
        chamber = getattr(metadata.lookup(abbr=state), role.get("type") or "", None)
    except (KeyError, ValueError):  # not a state, or no state
        return False
    districts = chamber.districts if chamber else []
    if not districts or any(d.num_seats != 1 for d in districts):
        return False
    return str(role.get("district")) in {d.name for d in districts}


def guessed(rules, state, role):
    """Whether a date is a 12-31/01-01 placeholder and not the office's legal date."""
    days = [to_date(d) for k in ("start_date", "end_date") if (d := role.get(k))]
    return any(
        placeholder(d) and term_start(rules, state, role["type"], d.year) != d
        for d in days
    )


def collisions(rules, state, path, role, holders):
    """Other people's roles holding `role`'s seat for SHARED+ days of its span.

    Placeholder-dated roles are skipped: their spans are guesses.
    """
    if not role.get("start_date"):
        return []
    return [
        (p, r)
        for p, r in holders
        if p != path and days_shared(role, r) >= SHARED and not guessed(rules, state, r)
    ]


def double_booked(role, roles):
    """Whether another of the person's roles (any type) shares SHARED+ days with it."""
    return any(r != role and days_shared(role, r) >= SHARED for r in roles)


def merged_terms(old, new):
    """Roles that now span two or more separate terms of one seat (terms combined).

    "Separate" means BASE had them as roles of that seat overlapping no other role,
    so deleting a duplicate or an aggregate role (one that overlapped others) is not
    a merge. A deleted file (duplicate merge) has no new version, so it never counts.
    """
    old_roles = [r for r in old.get("roles") or [] if r.get("start_date")]
    separate = [
        r
        for r in old_roles
        if not any(
            o is not r and seat(o) == seat(r) and overlaps(o, r) for o in old_roles
        )
    ]
    found = []
    for role in new.get("roles") or []:
        if not role.get("start_date") or role in old_roles:
            continue
        lo, hi = span(role, pad=NEAR)
        inside = [
            r
            for r in separate
            if seat(r) == seat(role) and lo <= span(r)[0] and span(r)[1] <= hi
        ]
        if len(inside) > 1:
            found.append((role.get("type"), len(inside)))
    return found


def deleted_roles(old, new):
    """Roles BASE had that the working tree drops; an edited role pairs, not deletes.

    Every role of a deleted file counts: a merged duplicate can take a term with it.
    """
    return [
        a
        for _, a, b in pair("roles", old.get("roles") or [], new.get("roles") or [])
        if b is None and isinstance(a, dict)
    ]


def names(person):
    """A record's normalized `name` and `given_name family_name`."""
    given, family, name = (
        normalize(person.get(k)) for k in ("given_name", "family_name", "name")
    )
    return {n for n in (name, given and family and f"{given} {family}") if n}


def namesakes(path, person=None):
    """Other person files in the state with the same first initial and last name in
    the filename, or the same `name` (or given + family name) in the record, which
    catches a nickname filed under the legal name (Anne- vs Pinny-Beebe-Center).
    """
    stem = Path(path).stem.split("-")[:-5]  # drop the UUID
    key = (stem[0][0].lower(), stem[-1].lower()) if stem else None
    want = names(person or {})
    found = []
    for other, words, other_names in state_names(path.split("/")[1]):
        if other == path:
            continue
        if (words and (words[0][0].lower(), words[-1].lower()) == key) or (
            want & other_names
        ):
            found.append(other)
    return sorted(found)


@functools.cache
def state_names(state):
    """(path, filename words, names()) for every file in the state, parsed once."""
    return [
        (str(other), other.stem.split("-")[:-5], names(load(None, str(other))))
        for other in person_files(Path("data"), state)
    ]


def placeholder(value):
    return str(value)[5:] in ("12-31", "01-01")


def near_start(role, day):
    """Whether `day` is within NEAR days of `role` start: the previous term's end."""
    start = role.get("start_date")
    return bool(start) and abs((to_date(start) - day).days) < NEAR


def covers(role, day, pad=NEAR):
    """Whether `role` (start_date optional) includes `day`.

    Allows NEAR days before the start and `pad` days after the end.
    """
    return span(role, NEAR)[0] <= day <= span(role, pad)[1]


def ends_inside(day, role, pad):
    """Whether `day` is over `pad` days before the role's end, and not its start."""
    end = role.get("end_date")
    return not near_start(role, day) and (not end or (to_date(end) - day).days > pad)


def on_boundary(rules, path, role):
    """Whether end_date is a term-start date or the day before one; None if no rule."""
    entry, kind = rule_for(rules, role_state(path, role), role.get("type"))
    if kind != "rule":
        return None
    day = to_date(role["end_date"])
    entry = in_effect(entry, day)
    found = None
    for key in ("start", "repo"):
        rule = entry.get(key)
        if not rule or str(rule).lower() in NO_DATE:
            continue
        near = nearest(entry, key, day + dt.timedelta(days=1))
        found = found or near in (day, day + dt.timedelta(days=1))
    return found


def judge_deleted(rules, path, role, survivors):
    """deleted_verdict, with an end date that is no term boundary called out."""
    result, covered = deleted_verdict(role, survivors)
    if result in ("deleted-precise", "deleted-inside") and (
        on_boundary(rules, path, role) is False
    ):
        result = "deleted-odd-end"
    return result, covered


def dates(role):
    return f"{role.get('start_date') or ''}..{role.get('end_date') or ''}"


def role_span(role):
    """`type district start..end`, how a covering role is shown in `expected`."""
    return f"{label(role)} {dates(role)}"


def split_of(role, survivors):
    """The surviving roles of the same seat that cover `role` one after another."""
    if not role.get("start_date") or not role.get("end_date"):
        return []
    pads = [YEAR if placeholder(role[k]) else NEAR for k in ("start_date", "end_date")]
    start, end = span(role)
    reach, found = start + dt.timedelta(days=pads[0]), []
    dated = [r for _, r in survivors if seat(r) == seat(role) and r.get("start_date")]
    for other in sorted(dated, key=lambda r: span(r)[0]):
        lo, hi = span(other)
        if lo <= reach and hi > start and lo < end:
            found.append(other)
            reach = max(reach, min(hi, end) + dt.timedelta(days=NEAR))
    if len(found) < 2 or (end - span(found[-1])[1]).days > pads[1]:  # noqa: PLR2004
        return []
    return found


def deleted_verdict(role, survivors):
    """(verdict, covering role) for a deleted role; survivors = [(file, role), ...]."""
    start, end = role.get("start_date"), role.get("end_date")
    corrupt = start and end and to_date(end) < to_date(start)
    days = [to_date(end)] if corrupt else [to_date(d) for d in (start, end) if d]
    for where, other in survivors:
        if corrupt:
            same = other.get("jurisdiction") == role.get("jurisdiction")
        else:
            same = seat(other) == seat(role)
        # a 12-31/01-01 placeholder only says which year: it may run up to a year
        # past the survivor's end, never before its start
        pads = [YEAR if placeholder(d) else NEAR for d in days]
        if same and days and all(map(covers, [other] * len(days), days, pads)):
            name = role_span(other)
            result = "deleted-corrupt" if corrupt else "deleted-dup"
            if corrupt and (kept := other.get("end_date")):
                gap = abs((to_date(kept) - days[0]).days)
                if gap and gap < YEAR and placeholder(kept) and not placeholder(end):
                    result = "deleted-precise"
                elif gap >= NEAR and not near_start(other, days[0]):
                    result = "deleted-inside"
            elif end and ends_inside(to_date(end), other, pads[-1]):
                result = "deleted-inside"
            # fields beyond the seat and dates that only the deleted role records
            lost = sorted(
                k
                for k in role
                if k
                not in ("type", "district", "jurisdiction", "start_date", "end_date")
                and other.get(k) is None
            )
            if lost and result in ("deleted-dup", "deleted-corrupt"):
                result, name = "deleted-drops", f"{name} lacks {', '.join(lost)}"
            return result, (f"{where}: {name}" if where else name)
    if not corrupt and (parts := split_of(role, survivors)):
        return "deleted-split", "; ".join(map(role_span, parts))
    # the same chamber under another district still records the service
    for where, other in survivors:
        if (
            not corrupt
            and days
            and other.get("type") == role.get("type")
            and other.get("jurisdiction") == role.get("jurisdiction")
            and all(covers(other, d) for d in days)
        ):
            name = role_span(other)
            return "deleted-other-seat", (f"{where}: {name}" if where else name)
    return "deleted-LOST", ""


def check(rules, path, person, role, roles=()):
    entry, kind = rule_for(rules, role_state(path, role), role.get("type"))
    for field in ("start_date", "end_date"):
        if not role.get(field):
            continue
        value = str(role[field])
        head = path, person, label(role), field, value
        if kind != "rule":
            yield *head, kind or "no-rule", "", ""
            continue
        day = to_date(value)
        now = in_effect(entry, day)
        rule = now.get("start", "")
        # a `repo:` convention is still checkable when the legal rule isn't a date
        if str(rule).lower() in NO_DATE and not now.get("repo"):
            result = "off-cycle", ""
        else:
            departure = field == "end_date" and not any(
                seat(r) == seat(role) and near_start(r, day) for r in roles
            )
            result = verdict(entry, value, departure)
        yield *head, *result, "listed dates" if isinstance(rule, list) else rule


def write(row):
    # data can hold tabs
    sys.stdout.write("\t".join(" ".join(str(v).split()) for v in row) + "\n")


def main(argv=None):  # noqa: PLR0912
    parser = argparse.ArgumentParser()
    parser.add_argument("base")
    parser.add_argument("scope", nargs="*")
    parser.add_argument("--all", action="store_true", help="every role in scope")
    args = parser.parse_args(argv)

    rules = yaml.safe_load(RULES.read_text())
    for kind, old_path, new_path in changed_files(args.base, args.scope, args.all):
        path = new_path or old_path
        person = load(None, new_path)
        old = person if kind == "unchanged" else load(args.base, old_path)
        name = person.get("name") or old.get("name")
        roles, old_roles = person.get("roles") or [], old.get("roles") or []
        old_dates = {
            (r.get("type"), f, str(r.get(f)))
            for r in old_roles
            for f in ("start_date", "end_date")
        }

        def emit(who, value, result, expected="", *, _head=(path, name)):
            write((*_head, who, "roles", value, result, expected, ""))

        for role_type, count in merged_terms(old, person):
            emit(role_type, f"{count} terms -> 1 role", "merged-terms")
        gone = deleted_roles(old, person)
        survivors = [(None, r) for r in roles]
        if gone:
            survivors += [
                (other, r)
                for other in namesakes(path, person or old)
                for r in load(None, other).get("roles") or []
            ]
        for role in gone:
            emit(label(role), dates(role), *judge_deleted(rules, path, role, survivors))
        for role in roles:
            if role in old_roles and not args.all:
                continue
            for other in overlap(role, roles):
                emit(label(role), dates(role), "overlap", role_span(other))
            state = role_state(path, role)
            if role.get("start_date") and role.get("end_date"):
                years = too_long(rules, state, role["type"], *span(role))
                if years:
                    emit(label(role), dates(role), "too-long", f"{years}-year term")
            if single_member(rules, state, role):
                holders = seat_holders(state).get(seat(role), [])
                for other, theirs in collisions(rules, state, path, role, holders):
                    booked = double_booked(theirs, load(None, other).get("roles") or [])
                    result = "seat-collision-other" if booked else "seat-collision"
                    emit(label(role), dates(role), result, f"{other} {dates(theirs)}")
            for row in check(rules, path, name, role, roles):
                # an edit to another field (district) leaves the dates as they were
                if args.all or (role.get("type"), row[3], row[4]) not in old_dates:
                    write(row)


if __name__ == "__main__":
    main()
