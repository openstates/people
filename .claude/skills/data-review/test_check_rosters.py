"""Self-check: uv run python .claude/skills/data-review/test_check_rosters.py"""

import contextlib
import datetime as dt
import io
import os
import tempfile
import time
from pathlib import Path
from unittest import mock

import check_rosters as cr
from check_rosters import (
    _rosters,
    check,
    covers,
    fetch,
    judge,
    parse_ak,
    parse_ar,
    parse_me_house,
    parse_nh_org_day,
    parse_nh_sponsors,
    same_district,
    surname,
)


def test_cache():
    """A page that can still change is refreshed daily; a finished one never is."""
    this_year = dt.date.today().year
    pages = iter([b"one", b"two"])

    def download(_url):
        try:
            return next(pages)
        except StopIteration:
            raise OSError("offline") from None

    def age(days):
        for path in cr.CACHE.iterdir():
            os.utime(path, (time.time() - days * 86400,) * 2)

    with (
        tempfile.TemporaryDirectory() as tmp,
        mock.patch.multiple(cr, CACHE=Path(tmp), download=download),
        contextlib.redirect_stderr(io.StringIO()) as err,
    ):
        assert fetch("u", this_year) == "one"
        assert fetch("u", this_year) == "one"  # saved today
        age(2)
        assert fetch("u") == "one"  # a finished session
        assert fetch("u", this_year) == "two"  # the session is still running
        age(2)
        assert fetch("u", this_year) == "two"  # offline: the saved copy, with a warning
        assert "offline" in err.getvalue()


def test_parsers():
    us_file = "data/us/legislature/x.yml"
    sd_role = {
        "type": "lower",
        "district": "69",
        "jurisdiction": "ocd-jurisdiction/country:us/state:sd/government",
    }
    with mock.patch.dict(_rosters, sd=[("2021-02-01", "url", [("lower", "69", "x")])]):
        role = {**sd_role, "start_date": "2020-11-18"}
        assert [r[4] for r in check(us_file, {"name": "A X"}, role)] == ["roster-ok"]
        old = {**sd_role, "start_date": "2010-11-18", "end_date": "2012-11-18"}
        assert [r[4] for r in check(us_file, {"name": "A X"}, old)] == ["no-roster"]
    assert surname("Timothy Lang, Sr., r") == "lang"
    assert surname("Juliet Harvey-Bolia") == "bolia"
    assert surname("John O\u2019Day") == "oday"
    org = """
                                   BELKNAP COUNTY (18)
Dist. No. 1 (1)    Tom Ploszaj, r
Dist. No. 2 (4)    Harry Bean, r; Jonathan Mackie, r
                   Norm Silber, r
2                               2 DECEMBER 2020 HOUSE RECORD
                                           CARROL COUNTY
Dist.No.2 (3)   Karen Umberger, r, Robert R. Cushing, d; Al Doe, d
"""
    assert parse_nh_org_day(org) == [
        ("lower", "Belknap 1", "ploszaj"),
        ("lower", "Belknap 2", "bean"),
        ("lower", "Belknap 2", "mackie"),
        ("lower", "Belknap 2", "silber"),
        ("lower", "Carroll 2", "umberger"),
        ("lower", "Carroll 2", "cushing"),
        ("lower", "Carroll 2", "doe"),
    ]
    assert parse_nh_sponsors("(Gilman, Rock. 18; Steven Smith, Sull. 11;") == [
        ("lower", "Rockingham 18", "gilman"),
        ("lower", "Sullivan 11", "smith"),
    ]
    ar = (
        'Representative <a href="/Legislators/Detail?member=Berry&amp;dd=1">Stan Berry'
        '</a></div><div><span class="screenreader">Chamber:</span>\n House </div>'
        '<span class="screenreader">District:</span>\n  68\n</div>'
    )
    assert parse_ar(ar) == [("lower", "68", "berry")]
    ak = (
        '<a href="x">Senator Wielechowski        </nobr></a></td>\n'
        "<TD align=center>H </TD><TD>Democrat"
    )
    assert parse_ak(ak) == [("upper", "H", "wielechowski")]
    ak = '<a href="x">Senator Stevens G      </nobr></a></td>\n<TD align=center>R </TD>'
    assert parse_ak(ak) == [("upper", "R", "stevens")]
    rows = [("lower", "68", "berry"), ("lower", "44", "cooper")]
    role = {"type": "lower", "district": "68"}
    assert judge(role, {"berry"}, rows) == ("roster-ok", "68")
    mismatch = judge({**role, "district": "44"}, {"berry"}, rows)
    assert mismatch == ("ROSTER-MISMATCH", "68")
    assert judge(role, {"story"}, rows) == ("roster-absent", "")
    assert same_district("Essex-Orleans", "Essex Orleans")
    me = (
        "<span>District 11 - Assistant Majority Leader - Ryan Fecteau (D - Biddeford)"
        "</span><span>District 102 -  - Abigail Griffin (R - Levant)</span>"
    )
    assert parse_me_house(me) == [
        ("lower", "11", "fecteau"),
        ("lower", "102", "griffin"),
    ]
    assert covers({"start_date": "2019-01-14", "end_date": "2023-01-08"}, "2021-02-01")
    ended = {"start_date": "2019-01-14", "end_date": "2021-01-10"}
    assert not covers(ended, "2021-02-01")
    late = {
        "start_date": "2022-09-05",
        "end_date": "2023-01-03",
    }  # a mid-term appointee
    assert covers(late, "2021-02-01..2022-12-31")
    assert not covers(late, "2021-02-01")
    assert not covers(ended, "2021-02-01..2023-01-01")
    assert not covers({"end_date": "2021-01-10"}, "2019-02-01")  # no start: unjudgeable


def test_missing_page():
    """A session that fails to load doesn't stop the check."""

    def source():
        yield "2021-02-01", "url", [("lower", "1", "x")]
        raise OSError("404")

    with (
        mock.patch.dict(cr.SOURCES, zz=({"lower"}, source)),
        contextlib.redirect_stderr(io.StringIO()) as err,
    ):
        assert len(cr.rosters("zz")) == 1
    assert "404" in err.getvalue()


if __name__ == "__main__":
    for name, test in list(globals().items()):
        if name.startswith("test_"):
            test()
    print("ok")
