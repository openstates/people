#!/usr/bin/env python3
"""Flatten a change to person YAML files into one fact per line, for data review.

    uv run python .claude/skills/data-review/extract_claims.py BASE [SCOPE ...] [--all]

Compares the working tree (commits, uncommitted edits and untracked files) with BASE,
usually `git merge-base <upstream>/main HEAD`. SCOPE is state codes (`ca fl`) or paths
(`data/de/executive`); default all of data/. --all also prints facts the change left
alone, and with a SCOPE it covers every person file in the scope, changed or not.

Output is tab-separated: file, person, change, field, old, new. `change` is one of
added/deleted/moved/edited/unchanged (a role or field removed from an edited file is
deleted, one added is added). List items (roles, party, offices...) are paired
by their identifying fields so an edited role prints as field-level old -> new.
"""

import argparse
import functools
import json
import re
import subprocess
from pathlib import Path

import yaml

LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
PERSON_DIRS = ("/executive/", "/legislature/", "/municipalities/", "/retired/")
# fields that identify a list item, so an edit pairs with its old version
ITEM_KEYS = {
    "roles": ("type", "district", "start_date"),
    "party": ("name",),
    "offices": ("classification",),
    "other_identifiers": ("scheme", "identifier"),
    "other_names": ("name",),
}


def git(*args):
    cmd = ["git", "-c", "core.quotepath=off", *args]
    return subprocess.run(cmd, capture_output=True, text=True, check=True).stdout  # noqa: S603


@functools.cache
def _cat(_cwd):
    """One long-lived `git cat-file` per repo: a process per file takes 13 ms."""
    return subprocess.Popen(
        ["git", "cat-file", "--batch"],  # noqa: S607
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
    )


def blob(name: str) -> bytes:
    """The content of a git object, by hash or `ref:path`."""
    proc = _cat(Path.cwd())
    assert proc.stdin
    assert proc.stdout
    proc.stdin.write(f"{name}\n".encode())
    proc.stdin.flush()
    header = proc.stdout.readline().split()
    if header[-1] == b"missing":
        raise FileNotFoundError(name)
    data = proc.stdout.read(int(header[2]))
    proc.stdout.read(1)
    return data


def load(ref, path):
    """A person record at `ref`, or in the working tree when `ref` is None."""
    if path is None:
        return {}
    data = blob(f"{ref}:{path}") if ref else Path(path).read_bytes()
    return yaml.load(data, LOADER) or {}  # noqa: S506 - a SafeLoader


def text(value):
    if value is None:
        return ""
    if isinstance(value, (dict, list)):
        return json.dumps(value, default=str, sort_keys=True)
    return " ".join(
        str(value).split()
    )  # data can hold tabs/newlines; keep the TSV intact


def pair(field, old_items, new_items):
    """Yield (label, old, new) for list items, pairing edits by identifying keys."""
    keys = ITEM_KEYS.get(field, ())
    old_left = [i for i in old_items if i not in new_items]
    new_left = [i for i in new_items if i not in old_items]
    for item in old_items:
        if item in new_items:
            yield f"{field}[{label(item, keys)}]", item, item
    # pair the closest matches first, so a role sharing only `type` with an edited
    # role can't claim it before the role that also shares the district
    scored = sorted(
        (
            (
                -sum(
                    isinstance(old, dict)
                    and isinstance(new, dict)
                    and old.get(k) == new.get(k)
                    for k in keys
                ),
                a,
                b,
            )
            for a, old in enumerate(old_left)
            for b, new in enumerate(new_left)
        ),
        key=lambda t: t[0],
    )
    # two roles of one type are two terms unless the seat or the start also matches
    need = -2 if field == "roles" else -1
    partner = {}
    for score, a, b in scored:
        if score <= need and a not in partner and b not in partner.values():
            partner[a] = b
    for a, old in enumerate(old_left):
        if a not in partner:
            yield f"{field}[{label(old, keys)}]", old, None
            continue
        new = new_left[partner[a]]
        for k in sorted(set(old) | set(new)):
            if old.get(k) != new.get(k):
                yield f"{field}[{label(old, keys)}].{k}", old.get(k), new.get(k)
    for b, new in enumerate(new_left):
        if b not in partner.values():
            yield f"{field}[{label(new, keys)}]", None, new


def label(item, keys):
    if not isinstance(item, dict):
        return text(item)
    return " ".join(text(item.get(k)) for k in keys if item.get(k) is not None) or "?"


def facts(old, new):
    for field in sorted(set(old) | set(new)):
        a, b = old.get(field), new.get(field)
        if isinstance(a, list) or isinstance(b, list):
            yield from pair(field, a or [], b or [])
        elif isinstance(a, dict) or isinstance(b, dict):
            for k in sorted(set(a or {}) | set(b or {})):
                yield f"{field}.{k}", (a or {}).get(k), (b or {}).get(k)
        else:
            yield field, a, b


def is_person(path):
    return path.endswith(".yml") and any(d in path for d in PERSON_DIRS)


def role_state(path, role):
    """The state whose rules a role follows: its jurisdiction's, else the folder's.

    They differ for a past state office on a member of Congress's file. A city or county
    office follows its charter, so it has none ('').
    """
    where = str(role.get("jurisdiction") or "")
    if "/place:" in where or "/county:" in where:
        return ""
    if m := re.search(r"country:us/(?:state|district|territory):(\w+)", where):
        return m[1]
    return "us" if "country:us/government" in where else path.split("/")[1]


def changed_files(base, scope, every_file=False):
    """Yield (kind, old_path, new_path) for person files in scope.

    Compares the working tree with base.
    """
    paths = [f"data/{s}" if re.fullmatch("[a-z]{2}", s) else s for s in scope]
    paths = paths or ["data"]
    seen = set()
    for line in git("diff", "--name-status", "-M", base, "--", *paths).splitlines():
        status, *names = line.split("\t")
        if not is_person(names[-1]):
            continue
        seen.add(names[-1])
        if status.startswith("R"):
            yield "moved", names[0], names[1]
        elif status == "A":
            yield "added", None, names[0]
        elif status == "D":
            yield "deleted", names[0], None
        else:
            yield "edited", names[0], names[0]
    for name in git(
        "ls-files", "--others", "--exclude-standard", "--", *paths
    ).splitlines():
        if is_person(name):
            seen.add(name)
            yield "added", None, name
    if every_file and scope:
        for name in git("ls-files", "--", *paths).splitlines():
            if is_person(name) and name not in seen:
                yield "unchanged", name, name


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("base")
    parser.add_argument("scope", nargs="*")
    parser.add_argument("--all", action="store_true", help="include unchanged facts")
    args = parser.parse_args()

    for kind, old_path, new_path in changed_files(args.base, args.scope, args.all):
        new = load(None, new_path)
        old = new if kind == "unchanged" else load(args.base, old_path)
        who = text(new.get("name") or old.get("name"))
        path = new_path or old_path
        if kind == "moved":
            print(path, who, "moved", "path", old_path, new_path, sep="\t")
        for field, a, b in facts(old, new):
            change = "added" if a is None else "deleted" if b is None else "edited"
            if a == b:
                change = "unchanged"
            if a != b or args.all:
                print(path, who, change, field, text(a), text(b), sep="\t")


if __name__ == "__main__":
    main()
