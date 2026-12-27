#!/usr/bin/env python3
"""Find a contributor's merged data fixes that later commits undid, and restore them.

Line diffs are useless here: the bot re-sorts lists and moves files between
legislature/ and retired/. So each file is reduced to a set of order-free facts
(this phone on the capitol office, this role with these dates), keyed by the UUID in
its filename. Every fact the author added should still be on main, and every fact the
author removed should still be gone. For each that isn't, history names the commit
that changed it.

  audit.py audit   [--author RE]... [--ref REF] [--since REF] [--check-urls]
                   [--out FILE]
  audit.py preview PR [PR ...]      same facts, against main with an unmerged PR applied
  audit.py restore FILE             put back the rows left in an audit's TSV
"""

from __future__ import annotations

import argparse
import csv
import re
import subprocess
import sys
import tempfile
from collections import Counter, defaultdict
from functools import cache
from pathlib import Path
from typing import NamedTuple

import check_links
import yaml
from extract_claims import LOADER, blob

BOT_AUTHORS = {"root", "openstates-bot", "Open States Bot"}
SETTINGS = "settings.yml"
COLUMNS = ["file", "want", "fact", "set_by"]
COLUMNS += ["dropped_by", "dropper", "merged_in", "hint"]
BULK_FILES = 25  # a commit touching more data files than this wasn't hand-checked
_ZERO = "0" * 40
_UUID = re.compile(r"([0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12})\.yml$")
_ROLE = ["type", "jurisdiction", "district", "start_date", "end_date", "end_reason"]

Fact = tuple[str, ...]


class Commit(NamedTuple):
    sha: str
    author: str
    date: str
    subject: str
    files: list[tuple[str, str, str]]  # path, old blob, new blob

    @property
    def bulk(self) -> bool:
        """Maintainers also commit whole bot runs under their own names."""
        return self.author in BOT_AUTHORS or len(self.files) > BULK_FILES


class Want(NamedTuple):
    present: bool
    commit: Commit


class Loss(NamedTuple):
    key: str
    path: str
    fact: Fact
    want: Want
    dropped: Commit | None
    merged: Commit | None
    hint: str


def git(*args: str, ok: tuple[int, ...] = (0,)) -> str:
    argv = ["git", "-c", "core.quotepath=off", *args]
    result = subprocess.run(argv, capture_output=True, check=False)  # noqa: S603
    if result.returncode not in ok:
        sys.exit(f"git {' '.join(args[:4])}: {result.stderr.decode()}")
    return result.stdout.decode()


def text(value: object) -> str:
    return "" if value is None else str(value)


def parse_facts(data: bytes) -> frozenset[Fact]:
    doc = yaml.load(data, LOADER) or {}  # noqa: S506 - a SafeLoader
    facts: set[Fact] = set()
    for key, value in doc.items():
        if isinstance(value, dict) and "vacancies" in value:  # settings.yml
            facts |= {
                (
                    "vacancy",
                    key,
                    *(text(v.get(k)) for k in ("chamber", "district", "vacant_until")),
                )
                for v in value["vacancies"] or []
            }
        elif key == "roles":
            facts |= {("role", *(text(r.get(k)) for k in _ROLE)) for r in value or []}
        elif key == "offices":
            facts |= {
                ("office", text(o.get("classification")), k, text(v))
                for o in value or []
                for k, v in o.items()
                if k != "classification" and v
            }
        elif isinstance(value, list):
            for item in value:
                parts = item.items() if isinstance(item, dict) else [("", item)]
                facts.add(
                    (
                        key,
                        *(f"{k}={text(v)}" if k else text(v) for k, v in sorted(parts)),
                    )
                )
        elif isinstance(value, dict):
            facts |= {(key, k, text(v)) for k, v in value.items()}
        elif value not in (None, ""):
            facts.add((key, text(value).lower() if key == "email" else text(value)))
    return frozenset(facts)


@cache
def facts_at(sha: str, path: str) -> frozenset[Fact]:
    """Facts in one version of a file, plus where it is filed."""
    if sha == _ZERO:
        return frozenset()
    try:
        facts = parse_facts(blob(sha))
    except yaml.YAMLError:
        print(f"warning: unparseable {path} ({sha[:10]})", file=sys.stderr)
        return frozenset()
    return (
        facts
        if path == SETTINGS
        else facts | {("exists",), ("dir", path.split("/")[2])}
    )


def key_of(path: str) -> str | None:
    if path == SETTINGS:
        return SETTINGS
    match = _UUID.search(path)
    return match[1] if match and path.startswith("data/") else None


def history(ref: str, *options: str) -> list[Commit]:
    out = git(
        *("log", "--reverse", "--topo-order", "--raw", "--no-abbrev", "--no-renames"),
        *("--format=@%H%x09%an%x09%cs%x09%s", *options, ref, "--", "data", SETTINGS),
    )
    commits: list[Commit] = []
    for line in out.splitlines():
        if line.startswith("@"):
            commits.append(Commit(*line[1:].split("\t", 3), files=[]))
        elif line.startswith(":"):
            meta, path = line.split("\t", 1)
            old, new = meta.split()[2:4]
            commits[-1].files.append((path, old, new))
    return commits


def before_after(commit: Commit) -> dict[str, tuple[set[Fact], set[Fact]]]:
    """Facts before and after a commit, per file key. A move is a delete plus an add."""
    sides: dict[str, tuple[set[Fact], set[Fact]]] = defaultdict(lambda: (set(), set()))
    for path, old, new in commit.files:
        if key := key_of(path):
            sides[key][0].update(facts_at(old, path))
            sides[key][1].update(facts_at(new, path))
    return sides


def author_options(authors: list[str]) -> list[str]:
    names = authors or [
        n
        for k in ("user.name", "user.email")
        if (n := git("config", k, ok=(0, 1)).strip())
    ]
    return ["--no-merges", "-i", *(f"--author={n}" for n in names)]


def commits_by(args: argparse.Namespace) -> list[Commit]:
    options = author_options(args.author)
    commits = history(args.ref, *options)
    if not commits:
        sys.exit(f"no commits by {options[2:]} on {args.ref}; pass --author")
    return commits


def wanted(commits: list[Commit]) -> dict[str, dict[Fact, Want]]:
    """What the author's commits, taken in order, say each file should hold."""
    wants: dict[str, dict[Fact, Want]] = defaultdict(dict)
    for commit in commits:
        for key, (old, new) in before_after(commit).items():
            if (
                "exists",
            ) in old - new:  # merged into another record: only "stay gone" matters
                wants[key] = {("exists",): Want(False, commit)}
                continue
            wants[key].update({f: Want(True, commit) for f in new - old})
            wants[key].update({f: Want(False, commit) for f in old - new})
    return wants


def snapshot(tree: str, keys: set[str]) -> dict[str, tuple[str, frozenset[Fact]]]:
    current: dict[str, tuple[str, frozenset[Fact]]] = {}
    for line in git("ls-tree", "-r", tree, "data", SETTINGS).splitlines():
        meta, path = line.split("\t", 1)
        key = key_of(path)
        if key in keys:
            facts = facts_at(meta.split()[2], path)
            if key in current:
                print(f"warning: two files share {key}: {path}", file=sys.stderr)
                facts |= current[key][1]
            current[key] = (path, facts)
    return current


def role_hint(fact: Fact, now: frozenset[Fact]) -> str | None:
    """Say so when a missing role still exists with an open date filled in."""
    seat, start, end = fact[1:4], fact[4], fact[5]
    for role in now:
        if role[0] == "role" and role[1:4] == seat and start in ("", role[4]):
            if not end and role[5]:
                return f"term closed: {role[5]}, verify the departure"
            if end in ("", role[5]):
                return "role completed"
            if role[5]:
                return f"term end changed: {end} to {role[5]}"
    return None


def hint_for(want: Want, fact: Fact, now: frozenset[Fact], bulk: bool) -> str:
    """A starting point for judging a loss, never a verdict."""
    hint = None
    if fact[0] == "vacancy":
        hint = "vacancy: check who holds the seat"
    elif fact[0] == "dir":
        hint = "moved: verify the departure"
    elif fact[0] == "role" and want.present:
        hint = role_hint(fact, now)
    elif fact[0] == "office" and want.present and ("dir", "retired") in now:
        hint = "office of a retired person"
    return hint or ("RESTORE?" if bulk else "small human edit")


def find_losses(
    wants: dict[str, dict[Fact, Want]], ref: str, author_commits: list[Commit]
) -> list[Loss]:
    current = snapshot(ref, set(wants))
    missing: dict[str, dict[Fact, Want]] = {}
    for key, facts in wants.items():
        now = current.get(key, ("", frozenset()))[1]
        if bad := {f: w for f, w in facts.items() if (f in now) != w.present}:
            missing[key] = bad
    if not missing:
        return []
    since = f"--since={author_commits[0].date} 00:00"
    drops: list[dict[tuple[str, Fact], Commit]] = []
    bulk: set[str] = set()
    for options in (["--no-merges"], ["--first-parent", "-m"]):
        found: dict[tuple[str, Fact], Commit] = {}
        for full in history(ref, since, *options):
            if full.bulk:
                bulk.add(full.sha)
            files = [f for f in full.files if key_of(f[0]) in missing]
            commit = full._replace(files=files)
            for key, (old, new) in before_after(commit).items():
                for fact, want in missing[key].items():
                    if (fact in old) == want.present != (fact in new):
                        found[key, fact] = commit
        drops.append(found)
    by_commit, by_merge = drops
    losses = []
    for key, facts in missing.items():
        path, now = current.get(key, ("", frozenset()))
        for fact, want in facts.items():
            path = path or next(p for p, *_ in want.commit.files if key_of(p) == key)
            dropped = by_commit.get((key, fact)) or by_merge.get((key, fact))
            merged = by_merge.get((key, fact))
            hint = hint_for(want, fact, now, not dropped or dropped.sha in bulk)
            losses.append(Loss(key, path, fact, want, dropped, merged, hint))
    return losses


def url_of(fact: Fact) -> str:
    if fact[0] not in ("links", "sources", "image"):
        return ""
    url = fact[-1].removeprefix("url=")
    return url if url.startswith("http") else ""


def check_urls(losses: list[Loss], cached: Path) -> list[Loss]:
    """Test every disputed URL with the repo's own, deliberately slow, checker."""
    status = check_links.check_urls(
        {u for x in losses if (u := url_of(x.fact))}, cached
    )
    checked = []
    for x in losses:
        state = status.get(url_of(x.fact), "")
        hint = x.hint
        if state.startswith("dead"):
            dead = "author's URL is dead now", "RESTORE? URL is dead"
            hint = dead[not x.want.present]
        elif state == "ok" and not x.want.present:
            hint = "removed URL loads: see why it was removed"
        elif state.startswith("unknown"):
            hint = "URL check inconclusive: open it"
        checked.append(x._replace(hint=hint))
    return checked


def returned_duplicates(
    wants: dict[str, dict[Fact, Want]], ref: str, start: str
) -> list[str]:
    """New files for a person whose duplicate the author merged away."""
    gone = {}
    for key, facts in wants.items():
        want = facts.get(("exists",))
        if want and not want.present:
            path = next(p for p, *_ in want.commit.files if key_of(p) == key)
            gone[path.split("/")[1], Path(path).name[: -len(key) - 5]] = (
                key,
                want.commit.sha,
            )
    live = set(git("ls-tree", "-r", "--name-only", ref, "data").splitlines())
    found = []
    for commit in history(
        ref, f"--since={start} 00:00", "--no-merges", "--diff-filter=A"
    ):
        for path, *_ in commit.files:
            key = key_of(path)
            if key in (None, SETTINGS) or path not in live or "/committees/" in path:
                continue
            old = gone.get((path.split("/")[1], Path(path).name[: -len(key) - 5]))
            if old and old[0] != key and commit.sha != old[1] and key not in wants:
                found.append(f"{path}  added by {commit.sha[:10]} {commit.author}")
    return found


def other_files(options: list[str], ref: str, since: str | None) -> list[str]:
    """The author's CI, script and doc files that someone else changed afterwards."""
    paths = {
        p
        for p in git(
            "log", *options, "--name-only", "--format=", ref, "--", ".", ":!data"
        ).split("\n")
        if p and p not in (SETTINGS, "uv.lock")
    }
    own = set(git("log", *options, "--format=%h", ref).split())
    report = []
    for path in sorted(paths):
        last = git("log", "-1", *options, "--format=%H", ref, "--", path).strip()
        log = ["log", "--no-merges", "--format=%h %an %cs %s", ref, f"^{last}"]
        if since:
            log.append(f"^{since}")
        lines = git(*log, "--", path).splitlines()
        later = [line for line in lines if line.split()[0] not in own]
        if later and git("diff", "--stat", last, ref, "--", path):
            report.append("\n    ".join([path, *later]))
    return report


def pr_number(commit: Commit | None) -> str:
    match = re.search(r"#(\d+)", commit.subject) if commit else None
    return f"#{match[1]}" if match else (commit.sha[:10] if commit else "")


def write(losses: list[Loss], out: Path) -> None:
    with out.open("w", newline="") as handle:
        rows = csv.writer(handle, delimiter="\t")
        rows.writerow(COLUMNS)
        for x in sorted(losses, key=lambda x: (x.path, x.fact)):
            rows.writerow(
                [
                    x.path,
                    "present" if x.want.present else "absent",
                    " | ".join(x.fact),
                    x.want.commit.sha[:10],
                    x.dropped.sha[:10] if x.dropped else "",
                    x.dropped.author if x.dropped else "",
                    pr_number(x.merged),
                    x.hint,
                ]
            )


def summarize(losses: list[Loss], total: int, what: str) -> None:
    groups: dict[tuple[str, ...], list[Loss]] = defaultdict(list)
    for x in losses:
        state = x.path.split("/")[1] if x.path != SETTINGS else SETTINGS
        who = (
            f"{x.dropped.sha[:10]} {x.dropped.date} {x.dropped.author}"
            if x.dropped
            else "?"
        )
        groups[state, who, pr_number(x.merged), x.hint.split(":")[0]].append(x)
    print(f"{len(losses)} of {total} facts {what}\n")
    for group, rows in sorted(groups.items(), key=lambda g: (g[0][3], -len(g[1]))):
        state, who, merged, hint = group
        kinds = Counter(x.fact[0] for x in rows).most_common(4)
        print(
            f"{hint:28} {state:12} {len(rows):4} facts "
            f"{len({x.key for x in rows}):4} files  "
            f"{who:42} {merged:11} {', '.join(f'{k} {n}' for k, n in kinds)}"
        )


def audit(args: argparse.Namespace) -> None:
    options = author_options(args.author)
    commits = commits_by(args)
    wants = wanted(commits)
    losses = find_losses(wants, args.ref, commits)
    if args.since:
        recent = set(git("rev-list", args.ref, f"^{args.since}").split())
        losses = [
            x
            for x in losses
            if (landed := x.merged or x.dropped) and landed.sha in recent
        ]
    if args.check_urls:
        losses = check_urls(losses, args.out.with_suffix(".urls.json"))
    names = ", ".join(o.removeprefix("--author=") for o in options[2:])
    print(f"{len(commits)} commits by {names} on {args.ref}")
    what = f"stopped holding since {args.since}" if args.since else "no longer hold"
    summarize(losses, sum(map(len, wants.values())), what)
    write(losses, args.out)
    print(f"\nrows: {args.out}")
    for title, lines in (
        (
            "merged duplicates that came back",
            returned_duplicates(wants, args.ref, commits[0].date),
        ),
        (
            "non-data files changed by others since",
            other_files(options, args.ref, args.since),
        ),
    ):
        print(f"\n{title}: {len(lines)}")
        print("\n".join(f"  {line}" for line in lines))


def preview(args: argparse.Namespace) -> None:
    """What each PR would undo, judged on the merge result, not the branch."""
    wants = wanted(commits_by(args))
    before = snapshot(args.ref, set(wants))
    for number in args.pr:
        git("fetch", "-q", args.remote, f"pull/{number}/head")
        head = git("rev-parse", "FETCH_HEAD").strip()
        tree, *rest = git(
            "merge-tree", "--write-tree", args.ref, head, ok=(0, 1)
        ).splitlines()
        conflicts = [line for line in rest if line.startswith("CONFLICT")]
        # a file with conflict markers says nothing: its CONFLICT line is the report
        unsettled = {key_of(x.split("\t", 1)[1]) for x in rest if "\t" in x}
        after = snapshot(tree, set(wants) - unsettled)
        undone = [
            (after.get(key, before[key])[0], want.present, fact)
            for key, facts in wants.items()
            if key in before and key not in unsettled
            for fact, want in facts.items()
            if (fact in before[key][1]) == want.present
            and (fact in after.get(key, ("", frozenset()))[1]) != want.present
        ]
        print(
            f"#{number}: would undo {len(undone)} facts; "
            f"{len(conflicts)} merge conflicts"
        )
        for path, present, fact in sorted(undone):
            verb = "drops" if present else "brings back"
            print(f"  {verb} {' | '.join(fact)}  ({path})")
        for line in conflicts:
            print(f"  {line}")


def replay(data: bytes, commits: list[Commit], key: str) -> bytes:
    """Apply the author's own diffs of one file on top of its current contents."""
    for commit in commits:
        sides = [(old, new) for p, old, new in commit.files if key_of(p) == key]
        old = next((o for o, _ in sides if o != _ZERO), None)
        new = next((n for _, n in sides if n != _ZERO), None)
        if not old or not new:
            continue
        with tempfile.TemporaryDirectory() as tmp:
            names = [Path(tmp, n) for n in ("now", "base", "mine")]
            for name, content in zip(names, (data, blob(old), blob(new)), strict=True):
                name.write_bytes(content)
            data = subprocess.run(  # noqa: S603
                [*["git", "merge-file", "-p", "--theirs"], *map(str, names)],
                capture_output=True,
                check=True,
            ).stdout
    return data


def repeats(data: bytes) -> int:
    """List items that say the same thing twice; a set of facts can't show them."""
    lists = [v for v in (yaml.load(data, LOADER) or {}).values() if isinstance(v, list)]  # noqa: S506
    return sum(len(v) - len(set(map(text, v))) for v in lists)


def restore_file(path: Path, rows: list[dict[str, str]], commits: list[Commit]) -> bool:
    """Try the ways to undo a loss; keep one only if just these facts changed."""
    key = key_of(path.as_posix()) or ""
    original = path.read_bytes()
    before = parse_facts(original)
    want = {r["fact"]: r["want"] == "present" for r in rows}
    touching = [c for c in commits if any(key_of(p) == key for p, *_ in c.files)]
    cited = [c for c in touching if c.sha[:10] in {r["set_by"] for r in rows}]
    gone = {f for f in before if want.get(" | ".join(f)) is False}
    pruned = check_links.remove_dead(original.decode(), {url_of(f) for f in gone})
    starts = [original, *([pruned.encode()] if pruned else [])]
    for chain in ([], cited, touching):
        for start in starts:
            data = replay(start, chain, key)
            try:
                after = parse_facts(data)
            except yaml.YAMLError:
                continue
            changed = {" | ".join(f): f in after for f in before ^ after}
            if changed == want and repeats(data) <= repeats(original):
                path.write_bytes(data)
                return True
    return False


def restore(args: argparse.Namespace) -> None:
    with args.tsv.open(newline="") as handle:
        by_file: dict[str, list[dict[str, str]]] = defaultdict(list)
        for row in csv.DictReader(handle, delimiter="\t"):
            by_file[row["file"]].append(row)
    commits = commits_by(args)
    manual = [
        (path, rows)
        for path, rows in sorted(by_file.items())
        if path == SETTINGS
        or not Path(path).exists()
        or not restore_file(Path(path), rows, commits)
    ]
    print(
        f"restored {len(by_file) - len(manual)} files; "
        f"{len(manual)} need a hand edit (untouched)"
    )
    for path, rows in manual:
        print(path)
        for row in rows:
            print(f"    {row['want']}: {row['fact']}  (from {row['set_by']})")


def main() -> None:
    parser = argparse.ArgumentParser(
        description=__doc__.split("\n")[0] if __doc__ else ""
    )
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument(
        "--author", action="append", default=[], help="default: git user"
    )
    common.add_argument("--ref", default="upstream/main")
    commands = parser.add_subparsers(required=True)
    sub = commands.add_parser("audit", parents=[common])
    sub.add_argument("--check-urls", action="store_true", help="test disputed URLs")
    sub.add_argument("--since", help="only losses that reached --ref after this ref")
    sub.add_argument(
        "--out", type=Path, default=Path(tempfile.gettempdir(), "undone.tsv")
    )
    sub.set_defaults(run=audit)
    sub = commands.add_parser("preview", parents=[common])
    sub.add_argument("pr", nargs="+")
    sub.add_argument("--remote", default="upstream")
    sub.set_defaults(run=preview)
    sub = commands.add_parser("restore", parents=[common])
    sub.add_argument("tsv", type=Path)
    sub.set_defaults(run=restore)
    args = parser.parse_args()
    args.run(args)


if __name__ == "__main__":
    main()
