#!/usr/bin/env python3
"""Merge duplicate person files, one facts file per run.

    uv run python .claude/skills/merge-duplicates/merge_duplicates.py ...
        plan IA --out F.yml
        apply F.yml [--dry-run]
        check IA [--base REF]

plan   finds a state's duplicate groups and writes everything that can be derived into
       F.yml. Each `null` left in it is a fact to research.
apply  refuses a group with a `null`, an overlap, a combined term or lost data. Merges
       the rest, deletes the merged files and updates duplicates.md.
check  runs the CI checks and the term-date check on the result, in parallel.

SKILL.md documents the fields of the facts file.
"""

from __future__ import annotations

import argparse
import copy
import datetime as dt
import json
import os
import re
import subprocess
import sys
import time
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from html import unescape
from itertools import pairwise
from pathlib import Path
from urllib.parse import parse_qsl, urlsplit

import requests
import yaml
from check_duplicate_people import (
    APART,
    DOC,
    NAMED,
    check_state,
    group_by_name,
    read_state,
)
from check_links import DEAD_CODES, TIMEOUT, USER_AGENT, host_of, skipped
from check_terms import (
    LEGISLATIVE,
    NEAR,
    RULES,
    label,
    overlap,
    placeholder,
    term_start,
    term_years,
    to_date,
    too_long,
)
from check_terms import role_span as role_label
from extract_claims import changed_files, git, load, role_state
from openstates import metadata
from openstates.models.people import Person
from openstates.utils.people import dump_obj

DATA = Path("data")
REPO = "openstates/people"
TODAY = dt.date.today()
SNAP = 4  # days: an existing date this close to the legal date means the legal date
GUESS = 62  # days: 12-31 or 01-01 can stand for a term that begins in Nov or Dec
SEARCHED = ("extras: ", "office: ", "email")  # details looked for on their pages
DIRECTORY = 20  # other people named on a page: it lists the members, not this one
SHARED = 3  # other people with the same phone number: it is a switchboard
PROFILE_HOSTS = ("wikipedia.org", "ballotpedia.org", "votesmart.org")
SEAT_WORDS = ("dist", "term", "sess", "leg", "chamber", "com")  # not a person's id
MISSING_PAGE = re.compile(
    r"page not found|can.t find that page|no longer active|domain is for sale", re.I
)
NO_BIRTH_DATE = "1900-01-01"  # a scraper's placeholder
OFFICE_FIELDS = ("address", "voice", "fax")
PER_HOST = 4  # requests to one site at a time
SHELL = "(same page for every URL)"
TINY_PAGE = 200  # characters of text: a parked domain or an empty shell


# --- reading -------------------------------------------------------------------------


def is_active(path: str) -> bool:
    return "/retired/" not in path


def active(g: dict) -> bool:
    """Whether the merged person holds an office, going by the folder it goes to."""
    return (g.get("folder") or Path(g["keep"]).parent.name) != "retired"


def page_urls(r: dict) -> set[str]:
    return {x["url"] for k in ("links", "sources") for x in r.get(k) or []}


def digits(value: object) -> str:
    return re.sub(r"\D", "", str(value))


def is_phone(value: object) -> bool:
    return bool(re.fullmatch(r"1?\d{10}", digits(value))) and "@" not in str(value)


# --- identity ------------------------------------------------------------------------


def suffix(r: dict) -> str:
    m = re.search(
        r"\b(jr|sr|ii|iii|iv)\b\.?", f"{r.get('name')} {r.get('suffix')}", re.I
    )
    return m[1].lower() if m else ""


def identity_tokens(r: dict) -> set[str]:
    """Values only one person can have. URLs of a seat's page don't count."""
    born = str(r.get("birth_date") or NO_BIRTH_DATE)
    found = {f"birth_date {born}"} if born != NO_BIRTH_DATE else set()
    found |= {f"{k} {v}".lower() for k, v in (r.get("ids") or {}).items() if v}
    found |= {
        f"{i['scheme']} {i['identifier']}" for i in r.get("other_identifiers") or []
    }
    for url in [*page_urls(r), r.get("image") or ""]:
        parts = urlsplit(url)
        host = (parts.hostname or "").removeprefix("www.")
        if host.endswith(PROFILE_HOSTS) and parts.path.strip("/"):
            found.add(f"{host}{parts.path.rstrip('/')}".lower())
        for key, value in parse_qsl(parts.query):
            k = key.lower()
            if k.endswith("id") and value and not any(w in k for w in SEAT_WORDS):
                found.add(f"{host} {k}={value}")
    return found


def identity(paths: list[str], people: dict[str, dict], owners: Counter) -> list[str]:
    """Tokens every file of the group has and no other file in the state has."""
    records = [people[p] for p in paths]
    births = {str(r["birth_date"]) for r in records if r.get("birth_date")}
    births -= {NO_BIRTH_DATE}
    if len({suffix(r) for r in records}) > 1 or len(births) > 1:
        return []  # father and son, or two people: always research
    shared = set.intersection(*(identity_tokens(r) for r in records))
    return sorted(t for t in shared if owners[t] == len(paths))


# --- terms ---------------------------------------------------------------------------


def law(state: str, role: dict) -> str:
    """The state whose term rules this role follows; '' for a city or county office."""
    return role_state(f"data/{state}/", role)


def seat(state: str, role: dict) -> tuple:
    """Type, district and, when it isn't an office of this state, the jurisdiction."""
    where = role.get("jurisdiction") if law(state, role) != state else ""
    return role["type"], str(role.get("district") or ""), where or ""


def snap(rules: dict, state: str, role: dict, value: object) -> object:
    """A year when `value` is that year's legal date give or take, else the ISO date."""
    if len(str(value or "")) < len("YYYY-MM-DD"):
        return None  # missing, or month or year only: research it
    day = to_date(value)
    where, kind = law(state, role), role["type"]
    guess = placeholder(day)
    if (day.month, day.day) == (12, 31) and term_years(rules, where, kind) > 2:  # noqa: PLR2004
        return None  # maybe not a year this office changes hands
    years = (day.year - 1, day.year, day.year + 1)
    legal = [d for y in years if (d := term_start(rules, where, kind, y))]
    best = min(legal, key=lambda d: abs((d - day).days), default=None)
    if best and abs((best - day).days) <= (GUESS if guess else SNAP):
        return best.year
    return None if guess else day.isoformat()


def plan_terms(rules: dict, state: str, records: list[dict]) -> list[dict]:
    """The group's existing roles, oldest first, as facts-file terms."""
    terms = []
    for role in [x for r in records for x in r.get("roles") or []]:
        kind, district, where = seat(state, role)
        term = {"type": kind}
        term |= {"district": district} if district else {}
        term |= {"jurisdiction": where} if where else {}
        term["start"] = snap(rules, state, role, role.get("start_date"))
        end = role.get("end_date")
        if end and len(str(end)) == len("YYYY-MM-DD") and to_date(end) > TODAY:
            year = snap(rules, state, role, end)  # else keep it: still being served
            term["end"] = year if isinstance(year, int) else str(end)
        elif end:
            term["end"] = snap(rules, state, role, end)
        if term not in terms:
            terms.append(term)
    doubts = [doubt(rules, state, t, terms) for t in terms]
    for term, why in zip(terms, doubts, strict=True):
        if why:
            term["note"] = f"existing {term['start']}..{term.get('end', '')}: {why}"
            term["start"] = None
            if last_day(rules, state, term) < TODAY:
                term["end"] = None
    return sorted(
        terms, key=lambda t: (str(t.get("end") or "9999"), str(t["start"] or ""))
    )


def last_day(rules: dict, state: str, term: dict) -> dt.date:
    """The end of a term, or today when it is still open."""
    end = term.get("end")
    return (end and term_date(rules, state, term, end)) or TODAY


def doubt(  # noqa: PLR0911 - one return per reason
    rules: dict, state: str, term: dict, others: list[dict]
) -> str:
    """Why an existing role can't be right as it stands, or ''."""
    start, end = term["start"], term.get("end")
    if not start or ("end" in term and not end):
        return ""
    first, last = term_date(rules, state, term, start), last_day(rules, state, term)
    if not first:
        return ""
    if years := too_long(rules, law(state, term), term["type"], first, last):
        return f"longer than one {years}-year term"
    if not end or last > TODAY:
        return ""
    # A vacancy is filled only until the next general election in most states.
    if isinstance(start, str) and isinstance(end, int) and end - first.year > 2:  # noqa: PLR2004
        return "a mid-term start this long is usually two terms"
    for o in others:
        if o is term or not o["start"] or not {o["type"], term["type"]} <= LEGISLATIVE:
            continue
        begins = term_date(rules, state, o, o["start"])
        ends = term_date(rules, state, o, o["end"]) if o.get("end") else TODAY
        if begins and ends and begins < last and first < ends:
            return f"overlaps {label(o)} {o['start']}"
    return ""


def term_date(rules: dict, state: str, term: dict, value: object) -> dt.date | None:
    """A facts-file date: a year is that year's legal date; `unknown` is no date."""
    if value == "unknown":
        return None
    if isinstance(value, int):
        day = term_start(rules, law(state, term), term["type"], value)
        if day is None:
            msg = f"{label(term)}: no term is known to start in {value}: write the date"
            raise ValueError(msg)
        return day
    # '2012' or '2012-04': its first day for the checks, `partial_starts` writes it back
    return dt.date.fromisoformat(f"{value}-01-01"[:10])


def partial_starts(rules: dict, state: str, terms: list[dict], roles: list) -> None:
    """Write '2012' and '2012-04' back as they are: the day isn't known."""
    for t in terms:
        v = t["start"]
        if isinstance(v, str) and re.fullmatch(r"\d{4}(-\d\d)?", v):
            key = (seat(state, t), term_date(rules, state, t, v))
            for r in roles:
                if (seat(state, r), r.get("start_date")) == key:
                    r["start_date"] = v


def close(a: object, b: object) -> bool:
    """Whether two dates mean the same day, one of them maybe a placeholder."""
    if not a or not b:
        return False
    near = GUESS if placeholder(a) or placeholder(b) else NEAR
    return abs((to_date(a) - to_date(b)).days) < near


def build_roles(
    rules: dict, state: str, terms: list[dict], old: list[dict]
) -> list[dict]:
    """Roles for `terms`, newest first, with the end_reason of the role replaced."""
    ours = next((r["jurisdiction"] for r in old if law(state, r) == state), None)
    roles = []
    for term in terms:
        start = term_date(rules, state, term, term["start"])
        end = term_date(rules, state, term, term["end"]) if "end" in term else None
        if "end" in term and not end:
            msg = f"{label(term)}: without an `end` they are still serving: give a date"
            raise ValueError(msg)
        jurisdiction = term.get("jurisdiction") or ours
        if not jurisdiction:
            raise ValueError(f"{label(term)}: add its `jurisdiction`")  # noqa: TRY003
        reasons = [
            r["end_reason"]
            for r in old
            if r.get("end_reason")
            and seat(state, r) == seat(state, term)
            and close(r.get("end_date"), end)
        ]
        reason = term.get("end_reason") or next(iter(reasons), None)
        role = {
            "start_date": start,
            "end_date": end,
            "type": term["type"],
            "jurisdiction": jurisdiction,
            "district": str(term.get("district") or ""),
            "end_reason": reason,
        }
        roles.append({k: v for k, v in role.items() if v})
    return sorted(roles, key=lambda r: str(r.get("start_date") or ""), reverse=True)


def unknown_district(state: str, role: dict) -> bool:
    """Whether `os-people lint` refuses the district: an old name since abolished."""
    if not role.get("district") or law(state, role) != state:
        return False
    try:
        place = metadata.lookup(abbr=state)
    except (KeyError, ValueError):
        return False
    chamber = getattr(place, role["type"], None)
    names = {d.name for d in getattr(chamber, "districts", None) or []}
    names |= {d.name for d in place.legacy_districts if d.chamber_type == role["type"]}
    return bool(names) and role["district"] not in names


def gap(role: dict, kept: list[dict]) -> bool:
    """Whether `role` runs on through a time when none of the `kept` terms do."""
    if not role.get("start_date") or not role.get("end_date"):
        return False
    terms = sorted(
        (to_date(n["start_date"]), to_date(n.get("end_date") or TODAY))
        for n in kept
        if n.get("start_date")
    )
    first, last = to_date(role["start_date"]), to_date(role["end_date"])
    return any(
        (b - a).days > GUESS and a > first and b < last
        for (_, a), (b, _) in pairwise(terms)
    )


def term_problems(
    rules: dict, state: str, g: dict, roles: list[dict], old: list[dict]
) -> list[str]:
    found = [
        f"{role_label(r)} ends before it starts"
        for r in roles
        if r.get("start_date")
        and r.get("end_date")
        and r["start_date"] >= r["end_date"]
    ]
    found += [
        f"{role_label(r)}: the linter doesn't know this district, so leave the term "
        "out and report it"
        for r in roles
        if unknown_district(state, r)
    ]
    undated = [seat(state, r) for r in roles if not r.get("start_date")]
    if len(undated) > len(set(undated)):
        found.append(
            "two terms in one seat have an `unknown` start: start each later one "
            "where the one before it ends"
        )
    for i, r in enumerate(roles):
        if r.get("start_date"):
            end = r.get("end_date") or TODAY
            years = too_long(rules, law(state, r), r["type"], r["start_date"], end)
            if years:
                found.append(
                    f"{role_label(r)} is longer than one {years}-year term: one entry "
                    "per term"
                )
        found += [
            f"{role_label(r)} overlaps {role_label(o)}"
            for o in overlap(r, roles[i + 1 :])
        ]
    serving = [r for r in roles if r.get("end_date", dt.date.max) > TODAY]
    started = [r for r in serving if r.get("start_date", TODAY) <= TODAY]
    if len(started) > 1:
        found.append(
            "holds two offices now, and the linter allows one: say so under `apart`, "
            "with a URL, and both files stay"
        )
    if serving and not active(g):
        found.append("still in office: set `folder` to where the file belongs")
    if not serving and active(g):
        found.append("no longer in office: set `folder: retired`")
    corrections = g.get("corrections") or {}
    for r in old:
        kept = [n for n in roles if seat(state, n) == seat(state, r)]
        lost = [
            k
            for k in ("start_date", "end_date")
            if r.get(k) and not any(close(r[k], n.get(k)) for n in kept)
        ]
        if gap(r, kept) and not lost and not corrections.get(role_label(r)):
            found.append(
                f"existing role `{role_label(r)}` covers a gap between terms: if they "
                "were out of office then, say so under `corrections`, with that text "
                "as the key"
            )
        if (lost or not kept) and not corrections.get(role_label(r)):
            found.append(
                f"existing role `{role_label(r)}` isn't in terms: add it, or say why "
                "it is wrong under `corrections`, with that text as the key"
            )
    existing = {role_label(build) for build in old}
    if any(role_label(r) not in existing for r in roles) and not g.get("sources"):
        found.append("terms changed: list where they come from under `sources`")
    return found


# --- details of a sitting member -----------------------------------------------------


def details(keep: dict, other: dict, found: dict[str, object]) -> None:
    """Add `other`'s changeable details that the merge would give `keep` to `found`."""

    def add(field: str, value: object) -> None:
        name, n = field, 2
        while name in found and found[name] != value:  # another file's, or office's
            name, n = f"{field} ({n})", n + 1
        found[name] = value

    for key in ("email", "image", "biography"):
        if other.get(key) and not keep.get(key):
            add(key, other[key])
    for block in ("extras", "ids"):
        have = keep.get(block) or {}
        for k, v in (other.get(block) or {}).items():
            if v and not have.get(k):
                add(f"{block}: {k}", v)
    links = {x["url"] for x in keep.get("links") or []}
    for x in other.get("links") or []:
        if x["url"] not in links:
            add(f"link: {x['url']}", x["url"])
    for o in other.get("offices") or []:
        mine = same_office(o, keep, other) or {}
        for k in OFFICE_FIELDS:
            if o.get(k) and not mine.get(k):
                add(f"office: {office_label(o)}: {k}", o[k])


def same_office(o: dict, keep: dict, other: dict) -> dict | None:
    """`keep`'s record of `other`'s office `o`.

    A person can have two unnamed district offices, so a shared name only counts when
    it is the only one, and a shared address or number always does.
    """
    mine, theirs = (
        [x for x in r.get("offices") or [] if office_key(x) == office_key(o)]
        for r in (keep, other)
    )
    for m in mine:
        if any(o.get(k) and o.get(k) == m.get(k) for k in OFFICE_FIELDS):
            return m
    return mine[0] if len(mine) == len(theirs) == 1 else None


def office_key(o: dict) -> tuple[str, str]:
    return o.get("classification") or "", o.get("name") or ""


def office_label(o: dict) -> str:
    return " ".join(filter(None, office_key(o)))


def fetch(urls: set[str]) -> dict[str, str]:
    """{url: page text}, '' for a dead page. At most PER_HOST requests per site.

    A page that didn't load is left out: many .gov sites refuse scripts, so only a
    person with a browser can tell whether it is gone.
    """
    hosts = defaultdict(list)
    for url in sorted(urls):
        if not skipped(url):
            hosts[host_of(url)].append(url)

    def run(urls: list[str]) -> dict[str, str]:
        out, failed = {}, 0
        with requests.Session() as s:
            s.headers["User-Agent"] = USER_AGENT
            for url in urls:
                if failed > 1:  # the site is down or refuses us: stop asking
                    break
                try:
                    r = s.get(url, timeout=TIMEOUT)
                    if r.ok:
                        out[url] = page_text(r.text)
                    elif r.status_code in DEAD_CODES:
                        out[url] = ""
                    else:
                        failed += 1
                except requests.RequestException:
                    failed += 1
                time.sleep(0.3)
        return out

    shares = [us[i::PER_HOST] for us in hosts.values() for i in range(PER_HOST)]
    with ThreadPoolExecutor(24) as pool:
        return {u: t for d in pool.map(run, shares) for u, t in d.items()}


def same_page(url: str) -> str:
    """The URL without the parts that don't change the page."""
    return re.sub(r"^https?://(www\.)?", "", url).rstrip("/").lower()


def page_text(html: str) -> str:
    html = re.sub(r"(?s)<(script|style)\b.*?</\1>|<!--.*?-->", " ", html)
    return " ".join(unescape(re.sub(r"<[^>]+>", " ", html)).split())


def phones(r: dict) -> set[str]:
    values = list((r.get("extras") or {}).values())
    values += [o.get(k) for o in r.get("offices") or [] for k in ("voice", "fax")]
    return {digits(v)[-10:] for v in values if v and is_phone(v)}


def current_type(r: dict) -> str | None:
    for role in r.get("roles") or []:
        end = role.get("end_date")
        start = role.get("start_date")
        if (not end or to_date(end) > TODAY) and (not start or to_date(start) <= TODAY):
            return role["type"]
    return None


def confirm(  # noqa: PLR0911, PLR0912 - one return per verdict
    field: str, value: str, keep: dict, pages: dict, others: list
) -> tuple:
    """(confirmed, note): the proof, False when nothing backs it, None to research."""
    family = str(keep.get("family_name") or "").casefold()
    on_file = {same_page(x["url"]) for x in keep.get("links") or []}
    if field.startswith("link: ") and same_page(value) in on_file:
        return False, "the same link is already on file"
    if field.startswith("link: ") or field == "image":
        text = pages.get(value)
        if text is None:
            return None, "did not load: open it yourself"
        if not text and field != "image":
            return False, "dead link"
        if text == SHELL:
            return (
                None,
                "the site needs JavaScript: open it in a browser or use its API",
            )
        if len(text) < TINY_PAGE or MISSING_PAGE.search(text):
            return None, "loads, but looks parked or removed"
        if family not in text.casefold():
            return None, "loads, but doesn't name them"
        page = text.casefold()
        named = sum(r["name"].casefold() in page for _, r in others if r.get("name"))
        if named >= DIRECTORY:
            return None, "names many members: does it open a page about this one?"
        return "page loads and names them", ""
    if is_phone(value):
        number = digits(value)[-10:]
        users = [(p, r) for p, r in others if number in phones(r)]
        if len(users) >= SHARED:
            office = current_type(keep)
            same = sum(is_active(p) and current_type(r) == office for p, r in users)
            if same >= SHARED:
                return f"switchboard of {same} other sitting {office} members", ""
            return False, f"switchboard, but not the one {office} members use"
    elif not (re.search(r"address|email", field) or "@" in str(value)):
        return None, "check it against a current bio"
    readable = {
        url: pages[url]
        for url in sorted(page_urls(keep))
        if len(pages.get(url) or "") >= TINY_PAGE and family in pages[url].casefold()
    }
    for url, text in readable.items():
        if value_in(value, text):
            return url, ""
        street = value.split(",", maxsplit=1)[0]
        if street != value and value_in(street, text):
            return None, f"{url} has the street, but not this whole address"
    if not readable:
        return None, "no page about them could be read: check a current one"
    return False, "on none of their current pages"


def value_in(value: str, text: str) -> bool:
    if is_phone(value):
        n = digits(value)[-10:]
        return bool(re.search(rf"{n[:3]}\D{{0,3}}{n[3:6]}\D{{0,3}}{n[6:]}(?!\d)", text))
    if "@" in value:
        return value.casefold() in text.casefold()
    plain, page = (re.sub(r"\W+", " ", s).casefold().strip() for s in (value, text))
    return plain in page


# --- plan ----------------------------------------------------------------------------


def run_gh(*args: str) -> str:
    cmd = ["gh", *args]
    return subprocess.run(cmd, capture_output=True, text=True, check=True).stdout  # noqa: S603


def open_prs() -> dict[str, list[int]]:
    """{path: open PRs that touch it}, leaving out this branch's own PR."""
    fields = "number,headRefName"
    listed = json.loads(
        run_gh("pr", "list", "--repo", REPO, "--limit", "200", "--json", fields)
    )
    here = git("branch", "--show-current").strip()
    numbers = [p["number"] for p in listed if p["headRefName"] != here]
    jq = ".[] | .filename, (.previous_filename // empty)"

    def files(n: int) -> list[str]:
        path = f"repos/{REPO}/pulls/{n}/files"
        return run_gh("api", "--paginate", path, "--jq", jq).splitlines()

    found = defaultdict(list)
    with ThreadPoolExecutor(8) as pool:
        for n, paths in zip(numbers, pool.map(files, numbers), strict=True):
            for path in set(paths):
                found[path].append(n)
    return found


def latest(path: str, r: dict) -> tuple:
    """Sort key: sitting member first, then the most recent service."""
    ends = [
        (str(x.get("end_date") or "9999"), str(x.get("start_date") or ""))
        for x in r.get("roles") or []
    ]
    return is_active(path), max(ends, default=("", "")), path


def plan(states: list[str], out: Path, offline: bool) -> int:
    rules = yaml.safe_load(RULES.read_text())
    prs = {} if offline else open_prs()
    groups, wanted, context = [], set(), []
    for state in states:
        records_by_path = read_state(DATA, state)
        people = {str(p): r for p, r in records_by_path.items()}
        owners = Counter(t for r in people.values() for t in identity_tokens(r))
        for (given, family), found in group_by_name(state, records_by_path).items():
            paths = sorted(
                map(str, found), key=lambda p: latest(p, people[p]), reverse=True
            )
            keep, *merge = paths
            records = [people[p] for p in paths]
            same = identity(paths, people, owners)
            g = {
                "who": f"{state} | {given} | {family}",
                "keep": keep,
                "folder": Path(keep).parent.name,
                "merge": merge,
                "open_prs": sorted({n for p in paths for n in prs.get(p, [])}),
                "same_person": True if same else None,
                "evidence": same,
                "decide": conflicts(records),
                "terms": plan_terms(rules, state, records),
                "existing_roles": [
                    role_label(x) for r in records for x in r.get("roles") or []
                ],
                "sources": [],
            }
            if is_active(keep):
                g["details"] = {}
                for p in merge:
                    details(people[keep], people[p], g["details"])
                others = [(p, r) for p, r in people.items() if p not in paths]
                context.append((g, people[keep], others))
                have = {same_page(x["url"]) for x in people[keep].get("links") or []}
                wanted |= {
                    v
                    for k, v in g["details"].items()
                    if k.startswith(("link: ", "image"))
                    and same_page(str(v)) not in have
                }
                if any(k.startswith(SEARCHED) for k in g["details"]):
                    wanted |= page_urls(people[keep])
            groups.append(g)
    pages = {} if offline else fetch(wanted)
    shells = Counter((urlsplit(u).hostname, text) for u, text in pages.items() if text)
    for u, text in pages.items():
        if shells[urlsplit(u).hostname, text] > SHARED:
            pages[u] = SHELL
    for g, keep, others in context:
        for field, value in g["details"].items():
            confirmed, note = confirm(field, str(value), keep, pages, others)
            g["details"][field] = {"value": value, "confirmed": confirmed}
            if note:
                g["details"][field]["note"] = note
    out.write_text(
        yaml.safe_dump(groups, sort_keys=False, allow_unicode=True, width=1000)
    )
    print(f"{len(groups)} groups written to {out}")
    for g in groups:
        print(f"  {g['who']}: {', '.join(open_questions(g)) or 'ready'}")
    return 0


def conflicts(records: list[dict]) -> dict[str, object]:
    """Facts the files disagree on that a person has only one of."""
    found = {}
    for key in ("birth_date", "death_date", "gender"):
        if len({str(r[key]) for r in records if r.get(key)} - {NO_BIRTH_DATE}) > 1:
            found[key] = None
    if len({r["party"][0]["name"] for r in records if r.get("party")}) > 1:
        found["party"] = None
    return found


def apart(g: dict) -> str:
    """Why the files stay as they are, if they do."""
    if g["same_person"] is False:
        return "; ".join(g.get("evidence") or [])
    return g.get("apart") or ""


def open_questions(g: dict) -> list[str]:
    """What still has to be researched before the group can be merged."""
    found = [f"in open PR #{n}" for n in g.get("open_prs") or []]
    if g["same_person"] is None:
        found.append("same_person")
    elif not g.get("evidence"):
        found.append("evidence for same_person")
    if apart(g):
        return found
    found += [f"decide {k}" for k, v in (g.get("decide") or {}).items() if v is None]
    for t in g["terms"]:
        found += [
            f"{label(t)} {k}" for k in ("start", "end") if k in t and t[k] is None
        ]
    details = g.get("details") or {} if active(g) else {}
    found += [field for field, d in details.items() if d["confirmed"] is None]
    return found


# --- apply ---------------------------------------------------------------------------


def keep_previous(keep: dict, other: dict) -> None:
    """Retired: save each value of `other` the merge would lose to `keep`'s own."""
    extras = keep["extras"] = keep.get("extras") or {}

    def save(name: str, value: object) -> None:
        have = {str(v).casefold() for v in extras.values()}
        if str(value).casefold() in have:
            return
        key, n = f"previous {name}", 2
        while key in extras:
            key, n = f"previous {name} {n}", n + 1
        extras[key] = value

    for key in ("email", "image", "biography"):
        old, new = other.get(key), keep.get(key)
        if old and new and str(old).casefold() != str(new).casefold():
            save(key, old)
    for k, v in (other.get("extras") or {}).items():
        if k in extras and str(extras[k]).casefold() != str(v).casefold():
            save(k, v)
    for k, v in (other.get("ids") or {}).items():
        have = (keep.get("ids") or {}).get(k)
        if v and have and v != have:
            save(k, v)
    for o in other.get("offices") or []:
        mine = same_office(o, keep, other) or {}
        for k in OFFICE_FIELDS:
            if o.get(k) and mine.get(k) and mine[k] != o[k]:
                save(f"{office_label(o)} {k}".strip(), o[k])


def drop_unconfirmed(other: dict, facts: dict) -> None:
    def drop(block: dict, key: str, value: object) -> None:
        if block.get(key) == value:
            del block[key]

    for field, d in facts.items():
        if d["confirmed"]:
            continue
        block, _, rest = re.sub(r" \(\d+\)$", "", field).partition(": ")
        if block in ("extras", "ids"):
            drop(other.get(block) or {}, rest, d["value"])
        elif block == "link":
            other["links"] = [
                x for x in other.get("links") or [] if x["url"] != d["value"]
            ]
        elif block == "office":
            name, _, k = rest.rpartition(": ")
            for o in other.get("offices") or []:
                if office_label(o) == name:
                    drop(o, k, d["value"])
        else:
            drop(other, block, d["value"])


def merge_offices(keep: dict, other: dict) -> list[dict]:
    offices = [dict(o) for o in keep.get("offices") or []]
    for o in other.get("offices") or []:
        mine = same_office(o, {"offices": offices}, other)
        if mine is None:
            offices.append(dict(o))
        else:
            mine |= {k: v for k, v in o.items() if v and not mine.get(k)}
    return [o for o in offices if any(o.get(k) for k in OFFICE_FIELDS)]


def merge_record(keep: dict, other: dict) -> None:
    """Add everything `keep` lacks from `other`. `keep`'s own values always win."""
    keep["offices"] = merge_offices(keep, other)
    names = [{"name": other["name"]}, *(other.pop("other_names", None) or [])]
    mine = keep.get("other_names") or []
    known = {keep["name"], *(x["name"] for x in mine)}
    new = [x for x in names if x["name"] not in known]
    keep["other_names"] = mine + new
    old_id = {"scheme": "openstates", "identifier": other["id"]}
    other["other_identifiers"] = [old_id, *(other.get("other_identifiers") or [])]
    for key, value in other.items():
        have = keep.get(key)
        if not have:
            keep[key] = value
        elif key in ("links", "sources"):
            on_file = {x["url"]: x for x in have}
            for x in value or []:  # one entry per page, note or not
                if x["url"] not in on_file:
                    have.append(x)
                    on_file[x["url"]] = x
                elif x.get("note"):
                    on_file[x["url"]].setdefault("note", x["note"])
        elif key == "other_identifiers":
            have += [x for x in value or [] if x not in have]
        elif isinstance(value, dict):
            have |= {k: v for k, v in value.items() if v and not have.get(k)}


def merge_group(rules: dict, state: str, g: dict) -> tuple[Person, list[str]]:
    """(merged person, problems). Writes nothing."""
    before = [load(None, p) for p in (g["keep"], *g["merge"])]
    keep, *others = copy.deepcopy(before)
    for r in (keep, *others):
        if str(r.get("birth_date")) == NO_BIRTH_DATE:
            del r["birth_date"]
    old_roles = [x for r in before for x in r.get("roles") or []]
    keep["roles"] = roles = build_roles(rules, state, g["terms"], old_roles)
    for k, v in (g.get("decide") or {}).items():
        keep[k] = [{"name": v}] if k == "party" and isinstance(v, str) else v
    if keep.get("party"):  # the current one first
        keep["party"].sort(key=lambda p: bool(p.get("end_date")))
    parties = [p["name"] for p in keep.get("party") or []]
    party_lost = [
        f"`{name}` isn't in `party`: list both with their dates, or say why it is "
        f"wrong under `corrections`, with `party {name}` as the key"
        for name in sorted({p["name"] for r in before for p in r.get("party") or []})
        if parties
        and not any(name in p for p in parties)
        and not (g.get("corrections") or {}).get(f"party {name}")
    ]
    facts = g.get("details") or {}
    unasked, settled = [], leaves([d["value"] for d in facts.values()])
    for other in others:
        if active(g):
            carried: dict[str, object] = {}
            details(keep, other, carried)
            unasked += [
                f"add `{k}` ({v}) to `details` and confirm it"
                for k, v in carried.items()
                if not leaves(v) <= settled
            ]
            drop_unconfirmed(other, facts)
        else:
            keep_previous(keep, other)
        merge_record(keep, other)
    for r in roles:
        if r.get("end_reason") == "Deceased" and not keep.get("death_date"):
            keep["death_date"] = str(r["end_date"])
    have = [x["url"] for x in keep.get("sources") or []]
    new = [{"url": u} for u in g.get("sources") or [] if u not in have]
    keep["sources"] = (keep.get("sources") or []) + new
    problems = term_problems(rules, state, g, roles, old_roles) + party_lost + unasked
    partial_starts(rules, state, g["terms"], roles)
    return Person.parse_obj(keep), problems + lost_data(g, before, keep)


def leaves(value: object) -> set[str]:
    """Every value inside nested lists and dicts, as case-folded text."""
    if isinstance(value, dict):
        value = list(value.values())
    if isinstance(value, list):
        return set().union(*map(leaves, value))
    return {str(value).casefold()} if value else set()


def lost_data(g: dict, before: list[dict], after: dict) -> list[str]:
    """Anything the merge dropped without a decision in the facts file."""
    details = (g.get("details") or {}).values()
    settled = {
        NO_BIRTH_DATE,
        *leaves([d["value"] for d in details if not d["confirmed"]]),
    }
    decided = {"roles", "party", *(g.get("decide") or {})}
    lists = ("other_names", "other_identifiers", "links", "sources")
    wanted = leaves([d["value"] for d in details if d["confirmed"]])
    for i, r in enumerate(before):
        whole = i == 0 or not active(g)
        wanted |= leaves([v for k, v in r.items() if k not in decided and whole])
        for item in [r["id"], r["name"], *(x for k in lists for x in r.get(k) or [])]:
            if not settled & leaves(item):  # a refused link takes its note with it
                wanted |= leaves((isinstance(item, dict) and item.get("url")) or item)
    kept = leaves(after)
    return [
        f"would lose `{v}`"
        for v in sorted(wanted - settled - kept)
        # an initial isn't lost when the name it stands for is there
        if not (re.fullmatch(r"\w\.?", v) and any(k.startswith(v[0]) for k in kept))
    ]


def apply(path: Path, dry_run: bool) -> int:  # noqa: PLR0912
    rules = yaml.safe_load(RULES.read_text())
    groups = yaml.safe_load(path.read_text())
    done, separate, blocked, finished = [], [], {}, 0
    for g in groups:
        state, given, family = g["who"].split(" | ")
        if not all(Path(p).exists() for p in g["merge"]):
            finished += 1
            continue
        problems = open_questions(g)
        if not problems and (why := apart(g)):
            if "http" in why:
                separate.append((state, given, family, why))
                continue
            problems = ["the reason to keep these files apart needs a source URL"]
        if not problems:
            try:
                person, problems = merge_group(rules, state, g)
            except ValueError as e:
                problems = [str(e)]
        if problems:
            blocked[g["who"]] = problems
        else:
            done.append((state, given, family, g, person))
    if not dry_run:
        for *_, g, person in done:
            keep = Path(g["keep"])
            path = keep.parent.with_name(g.get("folder") or keep.parent.name)
            path.mkdir(exist_ok=True)
            dump_obj(person, filename=path / keep.name)
            for p in [*g["merge"], *([keep] if path != keep.parent else [])]:
                Path(p).unlink()
        update_doc({g["who"].split(" | ")[0] for g in groups}, done, separate)
    print(f"{'would merge' if dry_run else 'merged'} {len(done)}")
    if finished:
        print(f"already merged {finished}")
    print(f"kept apart {len(separate)}, not done {len(blocked)}")
    for who, problems in blocked.items():
        print(f"  {who}:", *problems, sep="\n    ")
    return bool(blocked)


# --- duplicates.md -------------------------------------------------------------------

# Verdicts that need no second look; the facts file has the source of a mid-term date.
SETTLED = {
    "check_terms": {"ok", "repo-conv", "off-cycle", "departure", "appointed"}
    | {"no-rule", "deleted-dup", "deleted-split"},
    "check_rosters": {"roster-ok", "no-roster"},
}
RESOLVED = "\n## Resolved\n"


def update_doc(states: set[str], done: list[tuple], separate: list[tuple]) -> None:
    """Rewrite the list of open groups; record those merged or kept apart."""
    head, resolved = DOC.read_text().split(RESOLVED, 1)
    head, _, notes = head.partition(APART)
    entries = {
        m.groups(): line for line in notes.splitlines() if (m := NAMED.match(line))
    }
    entries |= {(s, g, f): f"- `{s}` `{g}` `{f}`: {why}" for s, g, f, why in separate}
    known = entries.keys()
    intro, *parts = re.split(r"^## (\w\w)\n", head, flags=re.M)
    sections = dict(zip(parts[::2], parts[1::2], strict=True))
    states = states | sections.keys()  # other pull requests have fixed some of these
    was = {
        (s, *names)
        for s in sections
        for names in re.findall(r"^- `(.*?)` `(.*?)`$", sections[s], re.M)
    }
    open_now = set()
    for s in states:
        sections.pop(s, None)
        body = ""
        for (given, family), paths in check_state(DATA, s).items():
            if (s, given, family) in known:
                continue
            open_now.add((s, given, family))
            body += f"- `{given}` `{family}`\n"
            body += "".join(f"  - `{p}`\n" for p in paths)
        if body:
            sections[s] = f"\n{body}\n"
    listed = "".join(f"## {s}\n{sections[s]}" for s in sorted(sections))
    for text, n in (
        ("States with duplicates", len(sections)),
        ("Duplicate name groups", len(re.findall(r"^- `", listed, re.M))),
        ("Files involved", len(re.findall(r"^  - `", listed, re.M))),
    ):
        intro = re.sub(rf"({text}: `)\d+", rf"\g<1>{n}", intro)

    merged = {(s, g, f) for s, g, f, *_ in done}
    month = f"{TODAY:%B %Y}"
    new = ""
    for s in sorted({d[0] for d in done}):
        new += f"\n### {s.upper()} merge, {month}\n\n"
        for state, given, family, g, _ in done:
            if state == s:
                ids = ", ".join(short_id(p) for p in g["merge"])
                proof = "; ".join(g["evidence"][:2])
                new += f"- `{s}` `{given}` `{family}`: {ids} "
                new += f"into {short_id(g['keep'])} ({proof})\n"
    if stale := sorted(was - open_now - merged - known):
        new += f"\n### No longer duplicates, {month}\n\nFixed by earlier commits:\n\n"
        new += "".join(f"- `{s}` `{g}` `{f}`\n" for s, g, f in stale)
    if entries:
        listed = f"{listed.rstrip()}\n{APART}\n" if listed else APART.lstrip() + "\n"
        listed += "\n".join(entries[k] for k in sorted(entries))
    text = f"{intro}{listed.rstrip()}\n{RESOLVED}{resolved.rstrip()}\n{new}"
    DOC.write_text(text)


def short_id(path: str) -> str:
    return Path(path).stem[-36:][:8]


# --- check ---------------------------------------------------------------------------


def check(states: list[str], base: str) -> int:
    changed = [new for *_, new in changed_files(base, []) if new]
    py, tools = sys.executable, Path(sys.executable).parent
    scripts = Path(".github/scripts")
    changed_args = ["--changed-files", *changed, "--base-ref", base]
    jobs = {f"lint {s}": [str(tools / "os-people"), "lint", s] for s in states}
    if changed:
        jobs["yamllint"] = [str(tools / "yamllint"), "-s", *changed]
        for name in ("check_duplicate_people", "check_role_dates"):
            jobs[name] = [py, str(scripts / f"{name}.py"), *changed_args]
    for name in ("check_terms", "check_rosters"):
        jobs[name] = [py, str(RULES.with_name(f"{name}.py")), base, *states]
    env = {**os.environ, "OS_PEOPLE_DIRECTORY": str(Path.cwd())}

    def run(cmd: list[str]) -> subprocess.CompletedProcess:
        return subprocess.run(  # noqa: S603
            cmd, capture_output=True, text=True, env=env, check=False
        )

    failed = 0
    with ThreadPoolExecutor(6) as pool:
        for name, r in zip(jobs, pool.map(run, jobs.values()), strict=True):
            lines = [
                x
                for x in (r.stdout + r.stderr).splitlines()
                if not x.startswith(("warning:", "  "))  # the errors are what matters
            ]
            print(f"{'ok  ' if r.returncode == 0 else 'FAIL'} {name}")
            if r.returncode:
                failed += 1
                print(*lines[-25:], sep="\n")
            elif name in SETTLED:
                for row in (x.split("\t") for x in r.stdout.splitlines()):
                    if not SETTLED[name] & set(row):
                        who = Path(row[0]).name[:-41]
                        print("    review:", " | ".join([who, *row[2:]]))
    left = sum(len(check_state(DATA, s)) for s in states)
    print(f"{left} duplicate groups left in {' '.join(states)}")
    return failed


def main() -> int:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("plan")
    p.add_argument("states", nargs="+", type=str.lower)
    p.add_argument("--out", required=True, type=Path)
    p.add_argument("--offline", action="store_true", help="skip open PRs and web pages")
    p = sub.add_parser("apply")
    p.add_argument("facts", type=Path)
    p.add_argument("--dry-run", action="store_true")
    p = sub.add_parser("check")
    p.add_argument("states", nargs="+", type=str.lower)
    p.add_argument("--base", default="upstream/main")
    args = parser.parse_args()
    if not DATA.is_dir():
        parser.error("run this from the root of the people repo")
    if args.cmd == "plan":
        return plan(args.states, args.out, args.offline)
    if args.cmd == "apply":
        return apply(args.facts, args.dry_run)
    return check(args.states, args.base)


if __name__ == "__main__":
    raise SystemExit(main())
