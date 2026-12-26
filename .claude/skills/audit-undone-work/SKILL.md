---
name: audit-undone-work
description: Use when openstates-bot PRs ("People legislators update", "People committee update", "automated-merge", "bot-pr-merge") are open or have just merged into openstates/people, or when someone asks whether their merged fixes are still on main, what the bot overwrote, reverted or undid, or to put lost phones, photos, links, dates or retirements back.
argument-hint: "[PR ...] [--author <name>] [--since <ref>]"
---

# Audit undone work

Automated updates replace whole fields with what their source has, so a merged fix can vanish
without a conflict or a failing check. [audit.py](audit.py) lists every fact a contributor's
commits added or removed that no longer holds, and the commit that changed it. **The script finds
losses; you decide which are wrong.** Its `hint` column is a starting point, not a verdict.

## 1. Set up

```bash
git fetch upstream main        # the remote for openstates/people; origin may be a stale fork
uv sync
git log upstream/main --no-merges --format='%an <%ae>' | sort | uniq -c | sort -rn | head -20
```

Pass every name or email the contributor commits under as its own `--author` (case-insensitive;
the default is this machine's git user). A missed name silently hides those commits.

Below, `audit.py` stands for `uv run python .claude/skills/audit-undone-work/audit.py`, run from the
repo root, and `$OUT` for an absolute path ending in `undone.tsv` in your scratch directory.

## 2. Find the losses

| Situation | Command |
|---|---|
| Bot PRs still open | `audit.py preview <PR> <PR> ... --author <name>` lists what each would undo if merged now |
| Bot PRs just merged | `audit.py audit --author <name> --since <main before they merged> --check-urls --out $OUT` |
| Full history | `audit.py audit --author <name> --check-urls --out $OUT` |

To find main before a merge: `git log --first-parent --format='%h %ci %s' upstream/main`.

`--check-urls` pauses between requests to a site, so a full-history run can take a few minutes: run
that one in the background. Results are cached beside `$OUT`; delete `undone.urls.json` to test again.

`audit` also reports merged duplicates that came back and CI, script or doc files someone else
changed. Read those diffs.

## 3. Judge every group

| Loss | Restore when |
|---|---|
| Phone, address, email, name, party date | The person still holds the seat and the setting commit cites a source |
| Photo (a swap is two rows, one `present` and one `absent`: keep both) | The author's URL loads |
| A past term's dates or district changed | Election results or the roster support the author's version |
| Removed link or photo came back | It is dead, or opens someone else's page (CA `aNN.asmdc.org` follows the seat). If it loads for the right person, leave it |
| `links` or `sources` from an old term | No: usually dead pages from merged duplicates |
| Term closed, moved to `retired/` | The departure is wrong or early. Check the roster, the seat's successor and the real term end. A correct future term end on a sitting member, or a House term closed by a move to the Senate, is fine |
| Vacancy changed | The seat is still empty: count its open roles on main against its number of seats (NH and others have multi-member districts) |
| Role completed | No: someone filled in a missing date |
| Office of a retired person | No: `retired/` files keep no offices |

An `end_date` within a day or two of the update that set it is usually made up. If the departure is
right but the date isn't, report it; don't undo the departure.

A maintainer's name on a commit doesn't make it deliberate: they also commit whole bot runs. Read
the commit. Small and specific means a decision to respect, whatever the table says; hundreds of
files means a bot run.

Read the setting commit (`git show <set_by>`) before restoring anything you can't place. When
`dropped_by` is a merge commit, use `git show -m --first-parent`.

## 4. Restore

Work on a new branch from `upstream/main` in its own worktree. Delete the rows you rejected from a
copy of `$OUT`, then:

```bash
uv run python .claude/skills/audit-undone-work/audit.py restore <kept rows>.tsv --author <name>
```

It replays the author's own diffs and writes a file only if exactly the kept facts change. Edit by
hand the files it lists as untouched: `settings.yml`, moves between folders (`git mv`), and lines
someone has edited since. Undoing an early retirement also means removing the vacancy added for it.

Run the checks from `.github/workflows/lint-yaml.yml`. Commit per state, naming in each message the
PR restored and the bot commit that undid it. Check open bot PRs for conflicts with
`git merge-tree --write-tree HEAD <PR head>`. Ask before pushing or opening a PR.

## 5. Report

1. Counts: facts checked, lost, restored, left alone.
2. A table per state: what was lost, how many people, the PR that merged it.
3. What was left alone and why, naming anyone whose departure is uncertain.
4. Whether the bot is still overwriting: compare the drop dates with the last restore. A bot PR
   generated before the restore merged proves nothing; the first run after it is the test.

## Common mistakes

- Comparing with `origin/main` when it is a fork that is weeks behind.
- Trusting line diffs: the bot re-sorts lists and moves files, so they are mostly noise.
- Checking only people: committee files and `settings.yml` lose fixes too.
- Re-adding phones to people an open bot PR retires: it only creates conflicts.
