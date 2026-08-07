#!/usr/bin/env python3
"""Scan a cloned CTF repo for challenges authored by Calle Svensson.

Two signals are combined and reported (no automatic copying happens here —
this only surfaces candidates for a human/agent to confirm):

1. In-repo metadata: greps all text files for author markers (name, email,
   the "zetatwo" / "Zeta Two" handle) and reports which files matched.
2. Git blame fallback: for directories one and two levels below the repo
   root, ranks commit authors by commit count on that path, for repos that
   don't carry explicit per-challenge author metadata.

Usage: find_author_challenges.py <path-to-cloned-repo>
"""
import re
import subprocess
import sys
from pathlib import Path

AUTHOR_PATTERNS = [
    "Calle Svensson",
    "calle.svensson@zeta-two.com",
    "zeta[ -]?two",
]


def grep_metadata(repo: Path):
    pattern = "|".join(AUTHOR_PATTERNS)
    try:
        result = subprocess.run(
            ["grep", "-riInE", pattern, "--", "."],
            cwd=repo,
            capture_output=True,
            text=True,
        )
    except FileNotFoundError:
        print("error: grep not found on PATH", file=sys.stderr)
        return []
    if result.returncode not in (0, 1):
        print(result.stderr, file=sys.stderr)
    lines = [l for l in result.stdout.splitlines() if "/.git/" not in l]
    return lines


def git_blame_summary(repo: Path):
    is_git = (repo / ".git").exists()
    if not is_git:
        return None

    candidates = set()
    for depth_glob in ("*", "*/*"):
        for p in repo.glob(depth_glob):
            if p.is_dir() and ".git" not in p.parts:
                candidates.add(p)

    summary = {}
    for path in sorted(candidates):
        rel = path.relative_to(repo)
        result = subprocess.run(
            ["git", "log", "--format=%an <%ae>", "--", str(rel)],
            cwd=repo,
            capture_output=True,
            text=True,
        )
        authors = [l for l in result.stdout.splitlines() if l.strip()]
        if not authors:
            continue
        counts = {}
        for a in authors:
            counts[a] = counts.get(a, 0) + 1
        top_author, top_count = max(counts.items(), key=lambda kv: kv[1])
        is_calle = any(re.search(p, top_author, re.IGNORECASE) for p in AUTHOR_PATTERNS)
        summary[str(rel)] = (top_author, top_count, len(authors), is_calle)
    return summary


def main():
    if len(sys.argv) != 2:
        print(f"usage: {sys.argv[0]} <path-to-cloned-repo>", file=sys.stderr)
        sys.exit(1)

    repo = Path(sys.argv[1]).resolve()
    if not repo.is_dir():
        print(f"error: {repo} is not a directory", file=sys.stderr)
        sys.exit(1)

    print(f"=== Metadata matches in {repo} ===")
    matches = grep_metadata(repo)
    if matches:
        for line in matches:
            print(line)
    else:
        print("(none found — this repo likely has no explicit per-challenge "
              "author metadata; rely on the git blame summary below, and "
              "confirm ambiguous directories with the user)")

    print()
    print(f"=== Git blame summary (top committer per top/second-level dir) ===")
    summary = git_blame_summary(repo)
    if summary is None:
        print("(not a git repository — no blame data available)")
    elif not summary:
        print("(no per-directory commit history found)")
    else:
        for rel, (top_author, top_count, total, is_calle) in sorted(summary.items()):
            marker = "  <-- likely Calle's" if is_calle else ""
            print(f"{rel}: top author = {top_author} ({top_count}/{total} commits){marker}")


if __name__ == "__main__":
    main()
