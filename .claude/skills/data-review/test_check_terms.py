"""Self-check: uv run python .claude/skills/data-review/test_check_terms.py"""

import contextlib
import datetime as dt
import io
import tempfile
from pathlib import Path

import yaml
from check_terms import (
    RULES,
    check,
    collisions,
    deleted_roles,
    deleted_verdict,
    double_booked,
    main,
    merged_terms,
    names,
    on_boundary,
    overlap,
    rule_date,
    single_member,
    term_start,
    too_long,
    verdict,
)
from extract_claims import git


def test_deleted_file():
    """main() judges the roles of a deleted duplicate file against its survivor."""
    role = {
        "type": "mayor",
        "jurisdiction": "ocd-jurisdiction/country:us/state:pa/place:x/government",
    }
    uid = "00000000-0000-0000-0000-00000000000"
    gone = Path(f"data/pa/retired/Pat-Q-Doe-{uid}1.yml")
    kept = Path(f"data/pa/municipalities/Pat-Doe-{uid}2.yml")
    with tempfile.TemporaryDirectory() as tmp, contextlib.chdir(tmp):
        for path, end in ((gone, "2022-01-01"), (kept, "2030-01-06")):
            path.parent.mkdir(parents=True)
            person = {"name": "Pat Doe", "roles": [{**role, "end_date": end}]}
            path.write_text(yaml.safe_dump(person))
        git("init", "-q")
        git("add", ".")
        who = ("-c", "user.name=t", "-c", "user.email=t@example.com")
        git(*who, "-c", "commit.gpgsign=false", "commit", "-qm", "base")
        gone.unlink()
        person["roles"][0]["start_date"] = "2020-01-06"
        kept.write_text(yaml.safe_dump(person))
        with contextlib.redirect_stdout(io.StringIO()) as out:
            main(["HEAD"])
    rows = [line.split("\t") for line in out.getvalue().splitlines()]
    assert [r[5] for r in rows if r[0] == str(gone)] == ["deleted-inside"], rows


def test_verdicts():  # noqa: PLR0915
    cases = {  # rule, election year -> date the repo already records
        ("Wed after 1st Mon of Jan", 2022): "2023-01-04",  # CT
        ("Mon after 2nd Tue of Jan", 2022): "2023-01-16",  # AL statewide
        ("Tue after 1st Mon of Jan", 2022): "2023-01-03",  # FL statewide
        ("Mon after Jan 1", 2022): "2023-01-02",  # CA statewide
        ("1st Mon of Dec", 2022): "2022-12-05",  # CA legislature, AK statewide
        ("2nd Mon of Jan", 2022): "2023-01-09",  # GA legislature
        ("2nd Tue of Jan", 2022): "2023-01-10",  # CO statewide
        ("day after election", 2022): "2022-11-09",  # AL legislature
        ("election", 2022): "2022-11-08",  # FL legislature
        ("Jan 3", 2024): "2025-01-03",  # US Congress
        ("15 days after election", 2018): "2018-11-21",  # OK legislature
        ("Tue after Dec 6", 2023): "2023-12-12",  # KY governor, odd-year election
        ("Mon after election", 2022): "2022-11-14",  # SC legislature
        ("Jan 2 not Sun", 2010): "2011-01-03",  # IA senate
        ("Jan 2 not Sun", 2022): "2023-01-02",
        ("1st Mon of Jan min Jan 3", 2022): "2023-01-03",  # WI legislature
        ("1st Mon of Jan min Jan 3", 2024): "2025-01-06",
    }
    for (rule, ey), want in cases.items():
        got = rule_date(rule, ey).isoformat()
        assert got == want, f"{rule} {ey}: {got} != {want}"
    entry = {"start": "Wed after 1st Mon of Jan"}
    assert verdict(entry, "2023-01-04") == ("ok", "")
    assert verdict(entry, "2023-01-09") == ("MISMATCH", "2023-01-04")
    assert verdict(entry, "2023-06-19") == ("off-cycle", "")
    assert verdict(entry, "2020-12-31") == ("MISMATCH", "2021-01-06")
    assert verdict({"start": "Jan 20"}, "2019-06-30")[0] == "off-cycle"
    assert verdict(entry, "2023-01") == ("partial", "2023-01-04")
    mayor = {
        "type": "mayor",
        "jurisdiction": "ocd-jurisdiction/country:us/state:ca/place:chico/government",
        "start_date": "2024-12",
    }
    ca = {"ca": {"executive": {"start": "Mon after Jan 1"}}}
    assert next(check(ca, "data/ca/municipalities/x.yml", "X", mayor))[5] == "no-rule"
    az = {"az": {"legislature": {"start": "varies", "repo": "2nd Mon of Jan"}}}
    sen = {"type": "upper", "district": "27", "start_date": "2015-01-12"}
    assert next(check(az, "data/az/legislature/x.yml", "X", sen))[5] == "repo-conv"
    sen = {**sen, "start_date": "2015-06-01"}
    assert next(check(az, "data/az/legislature/x.yml", "X", sen))[5] == "off-cycle"
    del az["az"]["legislature"]["repo"]
    sen = {**sen, "start_date": "2015-01-12"}
    assert next(check(az, "data/az/legislature/x.yml", "X", sen))[5] == "off-cycle"
    listed = {"start": ["2023-01-09", "2025-01-08"]}
    assert verdict(listed, "2025-01-08") == ("ok", "")
    assert verdict(listed, "2025-01-14") == ("MISMATCH", "2025-01-08")
    assert verdict(listed, "2015-01-07") == ("no-rule", "")  # outside the list
    gov = {
        "type": "governor",
        "jurisdiction": "ocd-jurisdiction/country:us/state:de/government",
    }
    two = {
        "roles": [
            {**gov, "start_date": "2017-01-17", "end_date": "2021-01-19"},
            {**gov, "start_date": "2021-01-19", "end_date": "2025-01-21"},
        ]
    }
    one = {"roles": [{**gov, "start_date": "2017-01-17", "end_date": "2025-01-21"}]}
    assert merged_terms(two, one) == [("governor", 2)]
    shifted = {"roles": [{**gov, "start_date": "2017-01-18", "end_date": "2025-01-21"}]}
    assert merged_terms(two, shifted) == [("governor", 2)]
    rep = {
        "type": "lower",
        "district": "WA-9",
        "jurisdiction": "ocd-jurisdiction/country:us/government",
    }
    terms = [
        {**rep, "start_date": "2021-01-03", "end_date": "2023-01-03"},
        {**rep, "start_date": "2023-01-03", "end_date": "2025-01-03"},
    ]
    aggregate = {
        "roles": [{**rep, "start_date": "1997-01-03", "end_date": "2030-12-31"}, *terms]
    }
    assert merged_terms(aggregate, {"roles": terms}) == []  # aggregate removed
    dup = {"roles": [*terms, {**terms[1], "end_date": "2025-01-02"}]}
    assert merged_terms(dup, {"roles": terms}) == []  # near-duplicate removed
    retired = {
        "roles": [*two["roles"][:1], {**two["roles"][1], "end_reason": "term ended"}]
    }
    assert merged_terms(two, retired) == []  # executive/ -> retired/, roles kept
    assert merged_terms(two, {}) == []  # duplicate record deleted
    assert merged_terms(one, two) == []  # a split is not a merge
    jan3 = {"start": "Jan 3"}
    assert verdict(jan3, "2025-01-20", departure=True) == (
        "departure",
        "2025-01-03",
    )  # resigned
    assert verdict(jan3, "2025-01-20") == (
        "MISMATCH",
        "2025-01-03",
    )  # a later term starts
    assert verdict(jan3, "2025-01-03", departure=True) == ("ok", "")
    assert (
        verdict(jan3, "2024-12-31", departure=True)[0] == "MISMATCH"
    )  # placeholder stays
    changed = {
        "start": "2nd Mon of Jan",
        "previous": [{"start": "1st Mon of Jan", "until": "2015-01-01"}],
    }
    assert verdict(changed, "2013-01-07") == ("ok", "")  # old law
    assert verdict(changed, "2023-01-09") == ("ok", "")  # new law
    assert verdict(changed, "2023-01-02")[0] == "MISMATCH"

    nh = "ocd-jurisdiction/country:us/state:nh/government"
    cur = {
        "type": "upper",
        "district": "16",
        "jurisdiction": nh,
        "start_date": "2022-12-07",
    }
    house = {
        "type": "lower",
        "district": "H 7",
        "jurisdiction": nh,
        "end_date": "2018-12-05",
    }
    bad = {**cur, "end_date": "2018-12-04"}  # copied start, real end
    assert deleted_verdict(bad, [(None, cur), (None, house)])[0] == "deleted-corrupt"
    assert deleted_verdict(bad, [(None, cur)])[0] == "deleted-LOST"
    dup_file = [("data/nh/retired/x.yml", {**house, "end_date": "2018-12-31"})]
    assert deleted_verdict(bad, dup_file) == (
        "deleted-precise",
        "data/nh/retired/x.yml: lower H 7 ..2018-12-31",
    )
    term = {**house, "start_date": "2016-12-07"}
    assert deleted_verdict(term, [(None, {**term, "end_date": "2018-12-04"})])[0] == (
        "deleted-dup"
    )
    eight = {**term, "district": "H 8"}
    assert deleted_verdict(term, [(None, cur), (None, eight)]) == (
        "deleted-other-seat",
        "lower H 8 2016-12-07..2018-12-05",
    )  # the same chamber under another district name still records the term
    assert (
        deleted_verdict(term, [(None, {**term, "type": "upper", "district": "8"})])[0]
        == "deleted-LOST"
    )  # another chamber doesn't
    old = {"roles": [cur, bad]}
    assert deleted_roles(old, {"roles": [cur]}) == [bad]
    moved = {"roles": [cur, {**bad, "start_date": "2016-12-07"}]}
    assert deleted_roles(old, moved) == []  # an edit, not a deletion
    # a bogus copy of the current role deleted while an older role of another
    # district is edited: the edit pairs with its own district, not the copy
    ten = {**house, "district": "H 10", "end_date": "2018-12-31"}
    gone = deleted_roles(
        {"roles": [cur, bad, ten]},
        {"roles": [cur, {**ten, "end_date": "2018-12-04"}]},
    )
    assert gone == [bad]
    assert deleted_roles(old, {}) == [cur, bad]  # a duplicate file deleted
    nh_rules = {"nh": {"legislature": {"start": "1st Wed of Dec"}}}
    path = "data/nh/legislature/x.yml"
    for end, want in (
        ("2016-12-06", True),
        ("2016-12-07", True),
        ("2016-06-01", False),
    ):
        assert on_boundary(nh_rules, path, {**cur, "end_date": end}) is want, end
    assert on_boundary({}, path, {**cur, "end_date": "2016-06-01"}) is None  # no rule
    late = {**house, "end_date": "2018-12-05"}
    assert deleted_verdict(bad, [(None, late)])[0] == "deleted-corrupt"  # a day apart
    far = [(None, {**house, "start_date": "2014-12-03", "end_date": "2020-12-31"})]
    assert deleted_verdict(bad, far)[0] == "deleted-inside"  # 2 years off: merged
    merged = {**house, "start_date": "2014-12-03", "end_date": "2022-12-07"}
    assert deleted_verdict(bad, [(None, merged)])[0] == "deleted-inside"
    nxt = {**house, "start_date": "2018-12-05", "end_date": "2020-12-02"}
    assert deleted_verdict(bad, [(None, nxt)])[0] == "deleted-corrupt"  # next term
    rep = {"type": "lower", "district": "1", "jurisdiction": nh}
    t1 = {**rep, "start_date": "2020-12-02", "end_date": "2022-12-07"}
    t2 = {**rep, "start_date": "2022-12-07"}
    assert overlap(t1, [t1, t2]) == []  # end == next start is not an overlap
    t0 = {**rep, "district": "2", "start_date": "2018-12-05", "end_date": "2022-12-07"}
    assert overlap(t1, [t0, t1, t2]) == [t0]
    pinny = {"name": "Pinny Beebe-Center", "given_name": "Anne"}
    assert names(pinny) == {"pinny beebe-center"}

    sen = {"type": "upper", "district": "H", "jurisdiction": "j"}
    pr_role = {**sen, "start_date": "2015-01-20", "end_date": "2023-01-16"}
    claman = {**sen, "start_date": "2015-01-20", "end_date": "2023-01-16"}
    house = {"type": "lower", "district": "21", "end_date": "2023-01-11"}
    holders = [("b.yml", claman)]
    assert collisions({}, "wv", "a.yml", pr_role, holders) == holders
    handover = {**sen, "start_date": "2023-01-01", "end_date": "2027-01-01"}
    assert collisions({}, "wv", "a.yml", pr_role, [("b.yml", handover)]) == []
    guess = {**sen, "start_date": "2015-01-01", "end_date": "2018-12-31"}
    assert (
        collisions({}, "wv", "a.yml", pr_role, [("b.yml", guess)]) == []
    )  # placeholder
    wv = {"wv": {"legislature": {"multi_member_until": "2022-12-01"}}}
    old_wv = {"type": "lower", "district": "48", "end_date": "2022-11-30"}
    assert not single_member(wv, "wv", old_wv)  # multi-member then
    assert single_member({}, "ar", {"type": "lower", "district": "49"})
    assert not single_member({}, "nh", {"type": "lower", "district": "Rockingham 6"})
    undated = {"type": "lower", "district": "3", "end_date": "2018-12-31"}
    kept = {**undated, "start_date": "2016-12-07", "end_date": "2018-12-04"}
    assert deleted_verdict(undated, [(None, kept)])[0] == "deleted-dup"  # placeholder
    corrupt = {"type": "upper", "start_date": "2021-04-06", "end_date": "2021-01-01"}
    later = {"type": "upper", "start_date": "2021-04-06"}  # starts after the end
    assert deleted_verdict(corrupt, [(None, later)])[0] == "deleted-LOST"
    resigned = {**undated, "end_date": "2018-12-04", "end_reason": "Resigned"}
    assert deleted_verdict(resigned, [(None, kept)]) == (
        "deleted-drops",
        "lower 3 2016-12-07..2018-12-04 lacks end_reason",
    )
    carried = {**kept, "end_reason": "Resigned"}
    assert deleted_verdict(resigned, [(None, carried)])[0] == "deleted-dup"
    # a deleted end well inside the survivor is a term boundary the survivor hides
    inside = {**undated, "end_date": "2018-12-04"}
    two_terms = {**kept, "end_date": "2020-12-02"}
    assert deleted_verdict(inside, [(None, two_terms)])[0] == "deleted-inside"
    # one role over two terms, replaced by both of them
    whole = {**undated, "start_date": "2017-01-01", "end_date": "2020-12-31"}
    later_term = {**kept, "start_date": "2018-12-04", "end_date": "2020-12-02"}
    halves = [(None, kept), (None, later_term)]
    assert deleted_verdict(whole, halves)[0] == "deleted-split"
    assert deleted_verdict(whole, [(None, kept)])[0] == "deleted-LOST"
    gap = {**later_term, "start_date": "2020-01-01"}
    assert deleted_verdict(whole, [(None, kept), (None, gap)])[0] == "deleted-LOST"
    first = {**kept, "end_reason": "x"}
    assert deleted_verdict(first, [(None, two_terms)])[0] == "deleted-inside"
    # the rule comes from the role's state, not the folder of the person's file
    ok_role = {
        "type": "lower",
        "jurisdiction": "ocd-jurisdiction/country:us/state:ok/government",
        "start_date": "2018-11-21",
        "end_date": "2026-11-17",
    }
    by_state = {
        "ok": {"legislature": {"start": "15 days after election"}},
        "us": {"legislature": {"start": "Jan 3"}},
    }
    us_path = "data/us/legislature/x.yml"
    assert next(check(by_state, us_path, "X", ok_role))[5] == "ok"
    assert on_boundary(by_state, us_path, {**ok_role, "end_date": "2018-11-21"})
    assert double_booked(claman, [claman, house])  # undated House role underneath
    assert not double_booked(claman, [claman, {**house, "end_date": "2015-01-20"}])


def test_terms():
    rules = {
        "az": {"legislature": {"start": "varies", "repo": "2nd Mon of Jan", "term": 2}},
        "ia": {"legislature": {"start": "Jan 1", "term": {"upper": 4, "lower": 2}}},
    }
    assert str(term_start(rules, "az", "lower", 2023)) == "2023-01-09"  # no legal date
    assert str(term_start(rules, "ia", "lower", 2023)) == "2023-01-01"
    assert term_start(rules, "zz", "lower", 2023) is None
    assert term_start(rules, "ia", "lower", 2022) is None  # no election in 2021
    ia = rules["ia"]["legislature"]
    assert verdict(ia, "2022-01-01") == ("placeholder", "")
    assert verdict({**ia, "elections": "odd"}, "2022-01-01") == ("ok", "")
    six = (dt.date(2017, 1, 1), dt.date(2023, 1, 1))
    assert too_long(rules, "ia", "upper", *six) == 4  # noqa: PLR2004
    assert not too_long(rules, "ia", "upper", dt.date(2019, 1, 1), six[1])
    assert not too_long(rules, "zz", "upper", *six)
    house = {"type": "lower", "jurisdiction": "j", "start_date": "2021-01-01"}
    senate = {**house, "type": "upper", "start_date": "2023-01-01"}
    assert overlap(senate, [house, senate]) == [house]  # both chambers at once
    assert overlap(senate, [{**house, "type": "mayor"}, senate]) == []
    seat_1 = {**house, "district": "1", "end_date": "2023-01-01"}
    held = [("b.yml", seat_1)]
    assert collisions(rules, "ia", "a.yml", seat_1, held) == held  # Jan 1 is legal here
    assert collisions(rules, "az", "a.yml", seat_1, held) == []  # a guess there
    other = {**seat_1, "district": "9", "start_date": "2023-01-01", "end_date": None}
    assert deleted_roles({"roles": [seat_1]}, {"roles": [other]}) == [seat_1]


def test_every_rule_parses():
    def walk(node, where):
        if isinstance(node, dict):
            for key, value in node.items():
                if key == "term":
                    years = value.values() if isinstance(value, dict) else [value]
                    assert all(isinstance(y, int) for y in years), where
                if key in ("start", "repo") and isinstance(value, str):
                    try:
                        rule_date(value, 2022)
                    except (ValueError, KeyError) as e:
                        raise AssertionError(f"{where}.{key}: {e}") from e  # noqa: TRY003
                walk(value, f"{where}.{key}")
        elif isinstance(node, list):  # `previous:` versions
            for i, item in enumerate(node):
                walk(item, f"{where}[{i}]")

    walk(yaml.safe_load(RULES.read_text()), "term-rules")


if __name__ == "__main__":
    for name, test in list(globals().items()):
        if name.startswith("test_"):
            test()
    print("ok")
