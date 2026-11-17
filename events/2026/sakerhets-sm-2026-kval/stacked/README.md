---
title: Stacked
event: Säkerhets-SM 2026 Kval
year: 2026
category: rev
difficulty: hard
tags: [crackme, stack]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-problemskapning.git
source_path: 2026-kval/rev/stacked
---

# Stacked

Are you the stack king? Can you stack them properly?

## Context

A hard reversing crackme centered on stack manipulation (flag hint:
"stack_em_h1gh").

## Files

- `challenge.c`, `Makefile` — challenge source and build files.
- `Dockerfile` — builds the binary `challenge` handed to contestants (not
  committed; CI builds it from the source above).
- `generate.py` — generates the stack program `program.{c,h}` (seeded, run
  by the Makefile).
- `GUIDE.md` — author's own challenge writeup.
- `validate.sh` — deployment validation script.
- `challenge.yml` — challenge metadata (author, flag, deployment config).
