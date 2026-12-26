"""Self-check: uv run python .claude/skills/audit-undone-work/test_audit.py"""

from __future__ import annotations

import os
import subprocess
import sys
import tempfile
from pathlib import Path

import audit

SCRIPT = Path(__file__).with_name("audit.py").resolve()
PERSON = "data/nd/legislature/Jo-Doe-00000000-0000-0000-0000-000000000001.yml"
BEFORE = """\
id: ocd-person/00000000-0000-0000-0000-000000000001
email: jo@nd.gov
offices:
- classification: capitol
  address: 600 E. Boulevard Ave.
links:
- url: https://a.example/
- url: https://dead.example/
"""
FIXED = BEFORE.replace("Ave.\n", "Ave.\n  voice: 701-555-0100\n").replace(
    "- url: https://dead.example/\n", ""
)
# The bot drops the phone, brings the link back, and makes two harmless edits.
BOT = BEFORE.replace("jo@", "Jo@").replace("id: ", "gender: Female\nid: ")


def run(*argv: str) -> str:
    return subprocess.run(argv, check=True, capture_output=True, text=True).stdout  # noqa: S603


def commit(author: str, content: str) -> None:
    Path(PERSON).write_text(content)
    run("git", "add", "-A")
    run(
        "git", "-c", f"user.name={author}", "-c", "user.email=x@x", "commit", "-qm", "x"
    )


def expect(condition: bool, message: str) -> None:
    if not condition:
        sys.exit(f"FAILED: {message}")


def main() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        os.chdir(tmp)
        run("git", "init", "-qb", "main")
        Path(PERSON).parent.mkdir(parents=True)
        Path("settings.yml").write_text("nd:\n  vacancies: []\n")
        for author, content in (("root", BEFORE), ("Alex", FIXED), ("root", BOT)):
            commit(author, content)
        flags = ("--author", "Alex", "--ref", "main")
        out = run(sys.executable, str(SCRIPT), "audit", *flags, "--out", "undone.tsv")
        rows = Path("undone.tsv").read_text().splitlines()[1:]
        expect(len(rows) == 2, f"want the phone and the link, got {rows}\n{out}")  # noqa: PLR2004
        run(sys.executable, str(SCRIPT), "restore", "undone.tsv", *flags)
        want = FIXED.replace("jo@", "Jo@").replace("id: ", "gender: Female\nid: ")
        got = Path(PERSON).read_text()
        expect(got == want, f"restore should keep the bot's other edits:\n{got}")
        typo = [sys.executable, str(SCRIPT), "preview", "1", "--author", "Typo"]
        result = subprocess.run(  # noqa: S603
            [*typo, "--ref", "main"], capture_output=True, check=False
        )
        expect(b"no commits by" in result.stderr, "a wrong name isn't an all-clear")
        os.chdir("/")
    expect(audit.repeats(b"links: [{url: a}, {url: a}]") == 1, "a repeated link")
    print("ok")


if __name__ == "__main__":
    main()
