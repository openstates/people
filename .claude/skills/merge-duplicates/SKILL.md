---
name: merge-duplicates
description: Use when asked to merge, resolve or clean up duplicate people in openstates/people - a state's groups in duplicates.md, two files for one legislator, mayor or governor after redistricting, a chamber move or a new office, or a failing check_duplicate_people.py.
argument-hint: "<state> [state ...]"
---

# Merge duplicates

[merge_duplicates.py](merge_duplicates.py) finds the pairs, works out everything the data and the
law can settle, and merges. **You research what it leaves as `null`**, check the terms it filled in
against the same source, and write the answers into the facts file. Never edit the person files by hand: the script's checks run on
the facts file, so a hand edit skips them.

Below, `merge.py` stands for
`uv run python .claude/skills/merge-duplicates/merge_duplicates.py`, run from the repo root, and
`$F` for an absolute path ending in `<state>.yml` in your scratch directory.

## 1. Plan

```bash
git fetch upstream main && git switch -c <state>-merge-duplicates upstream/main   # upstream = openstates/people
merge.py plan <state> --out $F      # about a minute; lists each group's open questions
```

One state per branch. Small states can share one.

## 2. Answer the open questions

| Field | What to put there |
|---|---|
| `same_person` | `true` or `false`, with the proof and its URL in `evidence`. The script sets `true` only when both files share an ID no one else in the state has |
| `terms` | Every term they served, one entry each: `type`, `district`, `start`, `end`. See below |
| `sources` | URLs the terms came from. They are added to the person's `sources` |
| `decide` | The right value where the files disagree on party, gender or birth date, or where the kept file's own value is wrong (another person's photo). For someone who switched party, a list with dates: `apply` won't drop a party without a reason under `corrections`. Ask when only one file has a party and the offices differ: people switch between them. `''` removes a value |
| `folder` | Where the merged file goes. `apply` stops when it doesn't fit the terms: a sitting mayor filed under `retired/`, or someone who has left office filed under `legislature/` |
| `details` | Sitting members only: `confirmed` is the URL that shows the old detail is still right, or `false` |
| `corrections` | Only for an existing role that is wrong: `{<its text from existing_roles>: <why, with URL>}` |
| `apart` | Only for one person who holds both offices today, such as a legislator who is also a mayor: say so, with a URL. The linter allows one current role per file, so both files stay |
| `open_prs` | An open PR already edits this person. Leave the group for later |

**Same person.** A matching name proves nothing, and neither do adjoining dates or the same seat:
sons follow fathers. Look for one biography that covers both offices, or matching birth dates.
Use `false` only when a source tells the two people apart.

**Terms.** Find the legislature's own service history, then its journals or rosters, then
Wikipedia. Ballotpedia and Vote Smart often refuse scripts: use another publisher, and don't retry or fetch
an archived copy to get around the refusal. Read a new site's `robots.txt` first. Three good histories refuse
AI agents or every robot, so only a person may look there: the Maine Law Library (history.mainelegislature.org), the
Missouri House archive (archive.house.mo.gov) and the Texas Legislative Reference Library (lrl.texas.gov).
Known histories:

| State | Service history |
|---|---|
| IA | `https://www.legis.iowa.gov/legislators/legislator/legislatorAllYears?personID=<id>` |
| AR | `https://www.arkleg.state.ar.us/Legislators/List?ddBienniumSession=2023%2F2023R` lists each session's members and districts (2005 on). A list can include members-elect |
| CA | `https://www.joincalifornia.com/candidate/<id>`: every race and office |
| CO | `https://content.leg.colorado.gov/sites/default/files/<year>-membership-of-the-senate-and-house-accessible.pdf` (2017 on): districts, resignations and replacements |
| FL | `https://www.flsenate.gov/Senators/<2008-2010>`: senators and districts by term |
| HI | `https://files.hawaii.gov/elections/files/results/<year>/general/histatewide.pdf`: districts from 1992. An unopposed winner is only in the `primary` file |
| ID | Blue Books: `https://archive.sos.idaho.gov/blue_book/bluebook-<yy-yy>.pdf` |
| IL | `https://www.ilga.gov/House/Members/Details/<id>`: years served |
| KS | Opening-day journals: `https://kslegislature.gov/historical_data/journals/<even year>/<year>_<H or S>_Journal_<MMDD>.pdf` |
| LA | `https://www.legis.la.gov/legisdocs/members/h1812-2028.pdf` and `s1812-2028.pdf`: every term. District numbers only from 2012 |
| MA | `https://electionstats.state.ma.us/candidates/view/<First-M-Last>`: every race; oaths in `https://malegislature.gov/Journal/House/<court>/<MM>-01-<YYYY>`. The API's `StartDate` is not a term date |
| MD | `https://mgaleg.maryland.gov/mgawebsite/Members/Details/<id>?ys=<year>RS`: all years served |
| ME | Legislative Record PDFs at `https://lldc.mainelegislature.org`: opening-day rosters with districts |
| MI | Michigan Manual, `https://www.legislature.mi.gov/documents/2023-2024/michiganmanual/2023-MM-Chapter3.pdf`: past members |
| MN | `https://www.lrl.mn.gov/legdb/fulldetail?ID=<id>`: every term with its district and legal dates. The id is the one in a house.mn.gov profile link |
| MS | `https://billstatus.ls.state.ms.us/members/<house or senate>/<name>.xml`: all years served |
| MT | `https://archive.legmt.gov/legislator-information/roster/individual/<id>.html`: all sessions, both chambers |
| ND | `https://ndlegis.gov/biography/<name>`: years, and the district for each session from 1997 |
| NH | The state manuals on archive.org, `https://archive.org/details/manualofnewhamps<9596 to 0910>newh`: House members by district. The scan misreads some names |
| NJ | `https://www.njleg.state.nj.us/api/legislatorData/legislatorBio/<id>`, field `LegService`: years by chamber |
| NV | [Nevada Legislators 1861-2025](https://www.leg.state.nv.us/Division/Research/Documents/Nevada_Legislators_1861-2025.pdf) for the years; `https://www.leg.state.nv.us/App/Legislator/A/<Assembly or Senate>/<84th2027>` for districts |
| NY | Wikipedia's `<n>th_New_York_State_Legislature` pages: members and districts by session |
| OH | `https://search-prod.lis.state.oh.us/api/v2/general_assembly_<n>/journals`: oaths and resignation letters. The date in a journal's name is YYYYDDMM |
| PA | `https://archives.house.state.pa.us/people/member-biography?ID=<id>`: House terms, special-election oaths and resignations. An old site's id can open another person here |
| SD | `https://sdlegislature.gov/api/Historical/AllFlatMembers` for everyone's years and remarks; `/api/SessionMembers/Session/<id>` for districts from 1997 (ids at `/api/Sessions`) |
| UT | `https://le.utah.gov/asp/roster/complist.asp?letter=<X>`: districts and years. It can miss a change of chamber |
| VA | `https://history.house.virginia.gov/members/<id>` (find the page by search); `http://legacylis.virginia.gov/cgi-bin/legp604.exe?<yy>1+mbr+<id>` for districts from 1994 |
| WA | [Members of the Legislature 1889-2025](https://leg.wa.gov/media/2f5orsfq/members-of-the-legislature-1889-2025.pdf): by district and year, with appointments and resignations |
| WI | `https://docs.legis.wisconsin.gov/<year>/legislators/assembly/<id>`: first year and earlier offices |
| WY | `https://web.wyoleg.gov/LsoService/api/legislator/<id>`, field `legPriorService` (seat and years; the id is the last number of the person's wyoleg.gov link) |

Add a state here when you find one that lists every term.

- **Regular term:** write the year (`start: 2021`). It is the year the term
  begins, so 2022 for a term that begins in December 2022. The script turns it into the legal date from
  [term-rules.yml](../data-review/term-rules.yml). A site's session dates ("01/11/2021 -
  01/08/2023") are not term dates.
- **Mid-term start or departure:** write the exact date (`start: '2019-09-16'`), and for a
  departure add `end_reason: Resigned` (or `Deceased`). When sources differ, use the one closest to the event: the
  oath, the official's own release, then news, then Wikipedia. A news story's own date is often the day
  after: use the day it says the event happened.
- **Terms already filled in come from the old files**, which can have the wrong seat or combine
  terms. A new district number copied onto earlier terms is common after redistricting, and a mayor's
  old end date is often election day. A `note` says why the script doubts one.
- **Still serving:** leave out `end` if the old role had none, and keep a future `end` as it is.
  An executive office or a mayor needs one: give the day the term ends.
- **One entry per term**, even when the seat didn't change, and for someone still serving too: a House
  member there since 2023 has a 2023 and a 2025 entry. Four-year terms need the election years:
  an exact start followed by a full term is two entries. Redistricting can put a
  senator up again after two years, so look up each election year for the seat instead of counting by four.
- **Elected but not yet sworn in:** leave the new term out and say so in the report.
- **Other offices they held** that neither file has, such as attorney general: add them when the source lists them.
- **No source for a start:** if the term before it has an end date, start this one the same day.
  If only the month or year is known, write that in quotes (`'2012-04'`, `'2012'`).
  Otherwise `unknown` leaves the date out. Say so in the report. An end date can't be
  `unknown`, because a role without one means still serving: give the best-supported date and mark it
  as inferred in the report.
- **A city or county office, or a seat in Congress:** keep the `jurisdiction` the script wrote. A city's
  dates are never turned into the state's: write each one out, from the city's charter or its minutes. An outgoing
  mayor's end is the day the successor took office, not election day or the year's first or last day.
  Where the council picks a mayor each year, look for years neither file has: the same person often serves again.
- **The script has no legal rule for the office:** read the constitution before the statute (it
  wins, and may cover only one chamber), add the rule to `term-rules.yml` with its citation, then
  use years.

**Details.** Old contact details are often out of date.

- A sitting member keeps one only if a page about them shows it today. An archived page, one for
  an earlier session or a list of all members doesn't count, and neither does a number in a site's footer.
- Compare the kept file with their current official page too, above all after a change of chamber: its own
  room and phone may be the old ones. Correct them through `decide: offices`.
- A fact that can't expire, such as a degree, needs only a reliable biography.
- An old link stays if it still opens a page about them. If the site needs JavaScript, look at it in
  a browser or through its API.
- If you can't confirm it, `false`.
- Read the ones the script confirmed too: a page can name a relative, or show a number for the whole
  building.
- When you change `folder` from `retired`, the old contact details in the kept file are unconfirmed as
  well. Check them the same way and correct them through `decide`.
- Retired people keep everything. The script saves a value that lost to a newer one as
  `previous <field>`.

**First names the script can't match.** It pairs files by first and last name, so Bill and William
are two people to it. Search the state for each surname in your batch, and add a missed file to
that group's `merge`, or make it `keep` if it is the one in office.

## 3. Merge and check

```bash
merge.py apply $F --dry-run         # fix what it reports; it names each problem
merge.py apply $F                   # merges every group with no problem left
merge.py check <state> --base upstream/main
```

`apply` skips a group that isn't ready and merges the rest, so you can fix `$F` and run it again.
It also updates this state's part of `duplicates.md`; pairs shown to be two people go under
`## Kept apart`. `check` ends with the number of groups left.

Read each `review:` line from `check`. `deleted-LOST` is expected only where a
`corrections` entry says the old role was wrong. A `seat-collision` means one of two people has the
wrong district or dates: check both. Anything else is a problem in the facts file. To redo a merge, `git checkout -- data duplicates.md`,
fix `$F` and apply again.

Then read `git diff` for a sitting member, a retired one and one with a mid-term start, if the
state has them.

## 4. Report

1. How many merged, how many stay apart (two people, or one in two offices), and how many are left, with the reason for each.
2. Dates that changed on existing roles, and any `corrections` or `unknown`.
3. Details that sitting members lost because nothing confirmed them.

Commit per state. Open a draft PR only if asked. List the legal rule for term dates and its
source in the description.
