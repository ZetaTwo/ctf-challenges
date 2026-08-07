#!/usr/bin/env python3
"""Regenerate the index table in the root README.md from per-challenge front-matter.

Walks events/*/*/README.md, parses each file's YAML front-matter, and writes a
Markdown table between the BEGIN/END markers in the root README.md.
"""
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
EVENTS_DIR = ROOT / "events"
ROOT_README = ROOT / "README.md"

BEGIN_MARKER = "<!-- BEGIN CHALLENGE INDEX -->"
END_MARKER = "<!-- END CHALLENGE INDEX -->"

FRONT_MATTER_RE = re.compile(r"^---\n(.*?\n)---\n", re.DOTALL)


def load_challenges():
    challenges = []
    for readme in sorted(EVENTS_DIR.glob("*/*/README.md")):
        text = readme.read_text()
        match = FRONT_MATTER_RE.match(text)
        if not match:
            print(f"warning: no front-matter found in {readme}", file=sys.stderr)
            continue
        meta = yaml.safe_load(match.group(1)) or {}
        meta["_path"] = readme.parent.relative_to(ROOT)
        challenges.append(meta)
    return challenges


def render_table(challenges):
    if not challenges:
        return "_No challenges archived yet._"

    def sort_key(c):
        return (str(c.get("year", "")), str(c.get("event", "")), str(c.get("title", "")))

    rows = [
        "| Year | Event | Challenge | Category | Difficulty |",
        "|---|---|---|---|---|",
    ]
    for c in sorted(challenges, key=sort_key):
        title = c.get("title", c["_path"].name)
        link = f"[{title}]({c['_path']}/README.md)"
        rows.append(
            f"| {c.get('year', '')} | {c.get('event', '')} | {link} "
            f"| {c.get('category', '')} | {c.get('difficulty', '')} |"
        )
    return "\n".join(rows)


def update_root_readme(table):
    text = ROOT_README.read_text() if ROOT_README.exists() else ""
    if BEGIN_MARKER not in text or END_MARKER not in text:
        raise SystemExit(
            f"root README.md is missing {BEGIN_MARKER} / {END_MARKER} markers"
        )
    before, rest = text.split(BEGIN_MARKER, 1)
    _, after = rest.split(END_MARKER, 1)
    new_text = f"{before}{BEGIN_MARKER}\n{table}\n{END_MARKER}{after}"
    ROOT_README.write_text(new_text)


def main():
    challenges = load_challenges()
    table = render_table(challenges)
    update_root_readme(table)
    print(f"indexed {len(challenges)} challenge(s)")


if __name__ == "__main__":
    main()
