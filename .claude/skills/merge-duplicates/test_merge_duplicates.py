"""Self-check: uv run python .claude/skills/merge-duplicates/test_merge_duplicates.py"""

from __future__ import annotations

import datetime as dt
import os
import tempfile
from pathlib import Path

import merge_duplicates as md
import yaml

JURISDICTION = "ocd-jurisdiction/country:us/state:ia/government"
HISTORY = "https://www.legis.iowa.gov/history?personID=7"
DOC = """# Duplicate people to fix

- States with duplicates: `9`
- Duplicate name groups: `9`
- Files involved: `9`

## ia

- `jo` `doe`
  - `x`
- `al` `gone`
  - `y`

## wy

- `cy` `coe`
  - `z`

## Resolved

### PR #1
"""


def role(
    start: str | None, end: str | None, district: str, kind: str = "lower"
) -> dict:
    dates = {"start_date": start, "end_date": end}
    dates = {k: v for k, v in dates.items() if v}
    return {**dates, "type": kind, "jurisdiction": JURISDICTION, "district": district}


def write(folder: str, name: str, n: int, roles: list[dict], **fields: object) -> str:
    given, family = name.split()[:2]
    uuid = f"{n:08d}-0000-0000-0000-000000000000"
    path = Path(f"data/ia/{folder}/{given}-{family}-{uuid}.yml")
    path.parent.mkdir(parents=True, exist_ok=True)
    person = {
        "id": f"ocd-person/{uuid}",
        "name": name,
        "given_name": given,
        "family_name": family,
        "party": [{"name": "Democratic"}],
        "roles": roles,
        "sources": [{"url": f"https://www.legis.iowa.gov/member?ga={n}&personID=7"}],
        **fields,
    }
    path.write_text(yaml.safe_dump(person, sort_keys=False))
    return str(path)


def plan() -> dict[str, dict]:
    md.plan(["ia"], Path("facts.yml"), offline=True)
    groups = yaml.safe_load(Path("facts.yml").read_text())
    return {g["who"].split(" | ")[1]: g for g in groups}


def apply(g: dict) -> int:
    Path("facts.yml").write_text(yaml.safe_dump([g], sort_keys=False))
    return md.apply(Path("facts.yml"), dry_run=False)


def test_sitting_member() -> None:
    new = write(
        "legislature",
        "Jo Doe",
        2,
        [role("2025-01-01", None, "85")],
        extras={"occupation": "Farmer"},
        offices=[{"classification": "capitol", "voice": "515-555-0100"}],
    )
    old = write(
        "retired",
        "Jo Doe",
        1,
        [role(None, "2025-01-01", "77")],
        extras={
            "occupation": "Teacher",
            "cell phone": "515-555-0111",
            "home phone": "1",
        },
        offices=[{"classification": "district", "address": "1 Main St"}],
        links=[{"url": "https://gone.example/", "note": "homepage"}],
    )
    g = plan()["jo"]
    assert (g["keep"], g["merge"], g["same_person"]) == (new, [old], True)
    assert "occupation" not in str(g["details"]), "the current value wins"
    assert g["terms"][0] == {
        "type": "lower",
        "district": "77",
        "start": None,
        "end": 2025,
    }
    assert apply(g) and Path(old).exists(), "an open question blocks the merge"

    for d in g["details"].values():
        d["confirmed"] = False
    g["details"]["extras: cell phone"]["confirmed"] = "https://example.com/jo"
    g["sources"] = [HISTORY]
    g["terms"][0]["start"] = 2021
    assert apply(g) and Path(old).exists(), "two terms in one entry block the merge"

    g["terms"][0]["start"] = 2023
    g["terms"].insert(
        0, {"type": "lower", "district": "77", "start": 2021, "end": 2023}
    )
    assert apply(g) == 0 and not Path(old).exists()
    person = md.load(None, new)
    assert person["extras"] == {"occupation": "Farmer", "cell phone": "515-555-0111"}
    assert [o["classification"] for o in person["offices"]] == ["capitol"]
    assert [str(r["start_date"]) for r in person["roles"]] == [
        "2025-01-01",
        "2023-01-01",
        "2021-01-01",
    ]
    assert person["other_identifiers"][0]["identifier"].startswith(
        "ocd-person/00000001"
    )
    doc = Path("duplicates.md").read_text()
    assert "Duplicate name groups: `0`" in doc
    assert "- `wy` `cy` `coe`" in doc.split(md.RESOLVED)[1], "fixed earlier"
    assert "`jo` `doe`: 00000001 into 00000002" in doc
    assert "- `ia` `al` `gone`" in doc.split("### No longer duplicates")[1]


def test_retired_keeps_everything() -> None:
    old = write(
        "retired",
        "Al Roe",
        3,
        [role("2019-01-01", "2021-01-01", "5")],
        email="al@old.example",
        extras={"occupation": "Teacher"},
        birth_date="1900-01-01",
        offices=[{"classification": "capitol", "voice": "515-555-0133"}],
        other_names=[{"name": "Al Roe"}],
        links=[
            {"url": "https://a.example/roe", "note": "homepage"},
            {"url": "https://a.example/old"},
            {"url": "https://a.example/old", "note": "homepage"},
        ],
    )
    new = write(
        "retired",
        "Al Roe",
        4,
        [role("2021-01-01", "2023-01-01", "5")],
        email="al@new.example",
        extras={"occupation": "Farmer", "degrees": [{"school": "ISU", "year": 1}]},
        offices=[{"classification": "capitol", "voice": "515-555-0144"}],
        links=[{"url": "https://a.example/roe"}],
    )
    g = plan()["al"]
    assert g["keep"] == new and "details" not in g
    g["decide"] = {"party": "Independent"}
    assert apply(g), "dropping a party needs a correction"
    left = {"name": "Democratic", "end_date": "2020"}
    g["decide"] = {"party": [left, {"name": "Independent", "start_date": "2020"}]}
    assert apply(g) == 0 and not Path(old).exists()
    person = md.load(None, new)
    assert person["email"] == "al@new.example"
    assert not person.get("other_names"), "their own name isn't an alias"
    assert person["links"] == [
        {"url": f"https://a.example/{x}", "note": "homepage"} for x in ("roe", "old")
    ]
    assert [p["name"] for p in person["party"]] == ["Independent", "Democratic"]
    assert "birth_date" not in person, "1900-01-01 is a placeholder"
    assert apply(g) == 0, "running it again is harmless"
    assert person["extras"] == {
        "occupation": "Farmer",
        "degrees": [{"school": "ISU", "year": 1}],
        "previous email": "al@old.example",
        "previous occupation": "Teacher",
        "previous capitol voice": "515-555-0133",
    }


def test_lost_service_blocks() -> None:
    write("retired", "Bo Poe", 5, [role("2013-01-01", "2015-01-01", "9")])
    write("retired", "Bo Poe", 6, [role("2021-01-01", "2023-01-01", "9")])
    g = plan()["bo"]
    first = g["terms"].pop(0)
    assert apply(g), "dropping a term needs a correction"
    g["terms"][-1]["end_reason"] = "Deceased"
    g["corrections"] = {f"lower 9 {first['start']}-01-01..2015-01-01": "not them, URL"}
    assert apply(g) == 0
    assert str(md.load(None, g["keep"])["death_date"]) == "2023-01-01"


def test_three_files() -> None:
    """Two old emails, two unnamed offices and an end_reason only one file has."""
    first = role("2019-01-01", "2020-05-04", "5")
    write("retired", "Cy Orr", 11, [first], email="right@x.gov")
    write(
        "retired",
        "Cy Orr",
        12,
        [{**first, "end_reason": "Resigned"}],
        email="stale@x.gov",
        middle_name="Quincy",
        offices=[{"classification": "district", "voice": "515-555-0177"}],
    )
    streets = [{"classification": "district", "address": a} for a in ("1 A St", "2 B")]
    new = write(
        "legislature", "Cy Orr", 13, [role("2025-01-01", None, "5")], offices=streets
    )
    g = plan()["cy"]
    emails = {k: d["value"] for k, d in g["details"].items() if k.startswith("email")}
    assert sorted(emails.values()) == ["right@x.gov", "stale@x.gov"]
    for d in g["details"].values():
        assert d["confirmed"] is None, "nothing could be read, so nothing is refuted"
        d["confirmed"] = "https://x.gov/orr" if d["value"] == "right@x.gov" else False
    assert apply(g) == 0
    person = md.load(None, new)
    assert person["email"] == "right@x.gov"
    assert person["roles"][1]["end_reason"] == "Resigned"
    assert person["offices"] == streets
    assert person["middle_name"] == "Quincy"


def test_back_in_office() -> None:
    """Both files are retired, but a later term is still running."""
    city = JURISDICTION.replace("government", "place:ames/government")
    old = {"type": "mayor", "jurisdiction": city, "start_date": "2018-01-02"}
    old["end_date"] = "2022-01-04"
    write("retired", "Flo Gee", 16, [old], email="flo@ames.example")
    new = write("retired", "Flo Gee", 17, [old])
    g = plan()["flo"]
    g["terms"].append({**g["terms"][0], "start": "2022-01-04", "end": "2099-01-01"})
    g["sources"] = ["https://ames.example/minutes"]
    assert apply(g), "a sitting mayor can't stay in retired/"
    g["folder"] = "municipalities"
    assert apply(g), "and their old email needs confirming"
    g["details"] = {"email": {"value": "flo@ames.example", "confirmed": False}}
    assert apply(g) == 0
    assert not Path(new).exists()
    moved = md.load(None, new.replace("retired", "municipalities"))
    assert "email" not in moved


def test_hidden_term() -> None:
    write("retired", "Hal Ivy", 18, [role(None, "2023-01-01", "7")])
    write("legislature", "Hal Ivy", 19, [role("2023-01-01", None, "8")])
    term = plan()["hal"]["terms"][-1]
    assert term["start"] is None and "longer than one 2-year term" in term["note"]


def test_unknown_end() -> None:
    write("retired", "Di Fox", 14, [role("2011-01-01", None, "9")])
    write("retired", "Di Fox", 15, [role("2021-01-01", "2023-01-01", "9")])
    g = plan()["di"]
    g["terms"][-1]["end"] = "unknown"
    assert apply(g), "a role with no end means still serving"


def test_linter_rules() -> None:
    rules = yaml.safe_load(md.RULES.read_text())
    city = JURISDICTION.replace("government", "place:ames/government")
    mayor = {"type": "mayor", "jurisdiction": city, "start_date": dt.date(2025, 5, 1)}
    old = [{**role(None, None, "9"), "start_date": dt.date(2025, 1, 1)}]
    g = {"folder": "legislature", "sources": ["x"]}
    found = md.term_problems(rules, "ia", g, [*old, mayor], [])
    assert any("two offices" in x for x in found)
    assert not md.unknown_district("ia", old[0])
    assert md.unknown_district("ia", role("1981-01-01", "1983-01-01", "999"))


def test_gap() -> None:
    """Out of office for two years that the old file's one role hid."""
    old = role("2011-01-01", "2017-01-01", "9")
    terms = [role(f"{y}-01-01", f"{y + 2}-01-01", "9") for y in (2011, 2015)]
    assert md.gap(old, terms)
    assert not md.gap(old, [*terms, role("2013-01-01", "2015-01-01", "9")])


def test_unknown_starts() -> None:
    rules = yaml.safe_load(md.RULES.read_text())
    roles = [
        {**role(None, None, "9"), "end_date": dt.date(y, 1, 1)} for y in (2013, 2015)
    ]
    g = {"folder": "retired", "sources": ["x"]}
    assert "unknown" in md.term_problems(rules, "ia", g, roles, [])[0]
    assert not md.term_problems(rules, "ia", g, roles[:1], [])
    seen = [{**role(None, None, "9"), "start_date": dt.date(2012, 4, 1)}]
    term = {"type": "lower", "district": "9", "start": "2012-04"}
    md.partial_starts(rules, "ia", [term], seen)
    assert seen[0]["start_date"] == "2012-04"


def test_father_and_son() -> None:
    write("retired", "Ed Lucio Jr.", 7, [role("2013-01-01", "2015-01-01", "3")])
    write("retired", "Ed Lucio III", 8, [role("2021-01-01", "2023-01-01", "3")])
    g = plan()["ed"]
    assert g["same_person"] is None, "a different suffix is never merged unresearched"
    g |= {"same_person": False, "evidence": ["father and son"]}
    assert apply(g), "needs a source"
    g["evidence"] = ["father and son: https://example.com/lucio"]
    assert apply(g) == 0
    assert "ed" not in plan(), "a pair shown to be two people isn't planned again"
    assert ("ed", "lucio") not in md.check_state(md.DATA, "ia"), "and passes CI"
    text = Path("duplicates.md").read_text()
    assert text.count("\n## Kept apart\n\n- `ia` `ed` `lucio`: father and son") == 1
    assert apply(g) == 0
    assert Path("duplicates.md").read_text().count("`ed` `lucio`") == 1


def test_dates() -> None:
    rules = yaml.safe_load(md.RULES.read_text())

    def snap(kind: str, value: str, where: str = JURISDICTION) -> object:
        office = {"type": kind, "jurisdiction": where}
        return md.snap(rules, "ia", office, value)

    city = JURISDICTION.replace("government", "place:ames/government")
    assert snap("mayor", "2022-01-08", city) == "2022-01-08", "not the governor's date"
    congress = "ocd-jurisdiction/country:us/government"
    assert (
        str(
            md.term_date(rules, "ia", {"type": "lower", "jurisdiction": congress}, 2019)
        )
        == "2019-01-03"
    )
    assert snap("lower", "2022-01-04") == "2022-01-04", "no Iowa term starts in 2022"
    assert snap("lower", "2022-01-01") is None, "a guess"
    nevada = {"type": "lower", "jurisdiction": JURISDICTION.replace("ia", "nv")}
    assert md.snap(rules, "nv", nevada, "2010-12-31") == 2010, "terms end in Nov"  # noqa: PLR2004
    assert str(md.term_start(rules, "ia", "lower", 2011)) == "2011-01-01"
    assert str(md.term_start(rules, "ia", "upper", 2011)) == "2011-01-03"
    assert str(md.term_start(rules, "fl", "lower", 2022)) == "2022-11-08"
    assert snap("upper", "2023-01-03") == 2023  # noqa: PLR2004
    assert snap("lower", "2020-12-31") == 2021  # noqa: PLR2004
    assert snap("lower", "2019-09-16") == "2019-09-16"
    combined = md.plan_terms(
        rules, "ia", [{"roles": [role("2019-03-25", "2023-01-03", "30", "upper")]}]
    )
    assert combined[0]["end"] is None, "a long mid-term start is probably two terms"
    house = role("2015-01-01", "2017-01-01", "3")
    wrong = role("2013-01-01", "2023-01-01", "23", "upper")
    terms = md.plan_terms(rules, "ia", [{"roles": [house, wrong]}])
    assert [t["start"] for t in terms if t["type"] == "upper"] == [None]
    assert snap("governor", "2021-12-31") is None


def test_details() -> None:
    keep = {
        "family_name": "Doe",
        "roles": [role("2023-01-01", None, "1", "upper")],
        "links": [{"url": "https://a.example/doe"}],
    }
    house = {
        "roles": [role("2023-01-01", None, "1")],
        "offices": [{"voice": "515-281-3221"}],
    }
    others: list[tuple[str, dict]] = [
        (f"data/ia/legislature/{i}.yml", house) for i in range(3)
    ]
    pages = {
        "https://a.example/doe": "Sen. Doe. Call (515) 555-0100. " * 9,
        "https://gone.example/": "",
        "https://parked.example/": "Doe",
    }

    def confirmed(field: str, value: str) -> object:
        return md.confirm(field, value, keep, pages, others)[0]

    assert confirmed("extras: cell phone", "515.555.0100") == "https://a.example/doe"
    assert confirmed("extras: cell phone", "515.555.0199") is False
    assert confirmed("extras: capitol phone", "515.281.3221") is False, "House number"
    assert confirmed("extras: occupation", "Teacher") is None
    pages["https://a.example/doe"] += " 16 W. Jones St., Rm. 1104, Ames"
    assert confirmed("office: capitol: address", "16 W Jones St, Rm 1104, Ames")
    assert confirmed("office: capitol: address", "16 W Jones St, Rm 9, Ames") is None
    assert confirmed("link: http://a.example/doe/", "http://a.example/doe/") is False
    assert confirmed("link: x", "https://gone.example/") is False
    assert confirmed("link: x", "https://parked.example/") is None
    assert confirmed("link: x", "https://blocked.example/") is None, "not proof"
    members = [f"Member{i} Name" for i in range(md.DIRECTORY)]
    others += [(f"data/ia/legislature/{m}.yml", {"name": m}) for m in members]
    pages["https://doe.example/"] = "Sen. Doe voted. " * 20
    pages["https://all.example/"] = "Doe " * 60 + " ".join(members)
    assert confirmed("link: x", "https://doe.example/")
    assert confirmed("link: x", "https://all.example/") is None, "a list of members"


if __name__ == "__main__":
    tests = [f for name, f in list(globals().items()) if name.startswith("test_")]
    for test in tests:
        with tempfile.TemporaryDirectory() as tmp:
            os.chdir(tmp)
            Path("data").mkdir()
            Path("duplicates.md").write_text(DOC)
            test()
            os.chdir("/")
    print(f"{len(tests)} tests ok")
