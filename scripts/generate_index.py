#!/usr/bin/env python3
"""Regenerate the generated tables.

Two tables are kept in sync:
- Challenge index: walks events/<year>/<event-slug>/<challenge>/README.md
  (event-slug carries a -quals/-finals suffix when an event has separate
  stages), parses each file's YAML front-matter, and writes a table between
  the CHALLENGE INDEX markers.
- Sources: reads docs/sources.yaml (event name / source repo / import status)
  and writes a table between the SOURCES markers in docs/MAINTAINING.md.

With --check, nothing is written; exits 1 if README.md is out of date.
"""
import re
import sys
import tomllib
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
EVENTS_DIR = ROOT / "events"
ROOT_README = ROOT / "README.md"
MAINTAINING_DOC = ROOT / "docs" / "MAINTAINING.md"
SOURCES_FILE = ROOT / "docs" / "sources.yaml"

CHALLENGE_BEGIN = "<!-- BEGIN CHALLENGE INDEX -->"
CHALLENGE_END = "<!-- END CHALLENGE INDEX -->"
SOURCES_BEGIN = "<!-- BEGIN SOURCES -->"
SOURCES_END = "<!-- END SOURCES -->"

FRONT_MATTER_RE = re.compile(r"^---\n(.*?\n)---\n", re.DOTALL)


def load_challenges():
    challenges = []
    for readme in sorted(EVENTS_DIR.glob("*/*/*/README.md")):
        text = readme.read_text()
        match = FRONT_MATTER_RE.match(text)
        if not match:
            print(f"warning: no front-matter found in {readme}", file=sys.stderr)
            continue
        meta = yaml.safe_load(match.group(1)) or {}
        meta["_path"] = readme.parent.relative_to(ROOT)
        manifest = readme.parent / "challenge.toml"
        if manifest.exists():
            meta["_ci"] = tomllib.loads(manifest.read_text()).get("status", "")
        challenges.append(meta)
    return challenges


def render_challenge_table(challenges):
    if not challenges:
        return "_No challenges archived yet._"

    def sort_key(c):
        return (str(c.get("year", "")), str(c.get("event", "")), str(c.get("title", "")))

    rows = [
        "| Year | Event | Challenge | Category | Difficulty | CI |",
        "|---|---|---|---|---|---|",
    ]
    for c in sorted(challenges, key=sort_key):
        title = c.get("title", c["_path"].name)
        link = f"[{title}]({c['_path']}/README.md)"
        rows.append(
            f"| {c.get('year', '')} | {c.get('event', '')} | {link} "
            f"| {c.get('category', '')} | {c.get('difficulty', '')} | {c.get('_ci', '')} |"
        )
    return "\n".join(rows)


def load_sources():
    if not SOURCES_FILE.exists():
        return []
    return yaml.safe_load(SOURCES_FILE.read_text()) or []


def render_sources_table(sources):
    if not sources:
        return "_No sources tracked yet._"

    rows = [
        "| Event | Repo | Path | Status |",
        "|---|---|---|---|",
    ]
    for s in sources:
        repo = s.get("repo") or "_unknown_"
        repo_cell = f"[{repo}]({repo})" if repo != "_unknown_" else repo
        path = s.get("path") or ""
        rows.append(f"| {s.get('event', '')} | {repo_cell} | {path} | {s.get('status', '')} |")
    return "\n".join(rows)


def replace_between_markers(text, begin, end, content):
    if begin not in text or end not in text:
        raise SystemExit(f"root README.md is missing {begin} / {end} markers")
    before, rest = text.split(begin, 1)
    _, after = rest.split(end, 1)
    return f"{before}{begin}\n{content}\n{end}{after}"


def main():
    challenges = load_challenges()
    readme = replace_between_markers(
        ROOT_README.read_text(), CHALLENGE_BEGIN, CHALLENGE_END,
        render_challenge_table(challenges),
    )

    sources = load_sources()
    doc = replace_between_markers(
        MAINTAINING_DOC.read_text(), SOURCES_BEGIN, SOURCES_END,
        render_sources_table(sources),
    )

    targets = [(ROOT_README, readme), (MAINTAINING_DOC, doc)]
    if "--check" in sys.argv[1:]:
        stale = [p.name for p, new in targets if new != p.read_text()]
        if stale:
            raise SystemExit(
                f"{', '.join(stale)} out of date: run scripts/generate_index.py"
            )
        print("generated tables are up to date")
        return

    for path, new in targets:
        path.write_text(new)
    print(f"indexed {len(challenges)} challenge(s), {len(sources)} source(s)")


if __name__ == "__main__":
    main()
