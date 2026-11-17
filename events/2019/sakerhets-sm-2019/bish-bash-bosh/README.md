---
title: Bish Bash Bosh
event: Säkerhets-SM 2019
year: 2019
category: rev
difficulty: unknown
tags: [instruction-counting, crackme]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-2019.git
source_path: reversing-bish-bash-bosh
---

# Bish Bash Bosh

What's the tactic sir?

## Context

A reversing crackme solvable via instruction counting — e.g. a breakpoint
in the outer loop (each further hit means a correct letter) or an
instruction-count tool like Intel PIN, per the author's own solution
notes.

## Files

- `bishbashbosh.c`, `build.sh` — challenge source and build script.
- `Dockerfile` — builds the binary `bishbashbosh` handed to contestants (not
  committed; CI builds it from the source above).
- `ORIGINAL_README.md` — author's original problem statement and
  solution notes (Swedish), preserved as-is.
