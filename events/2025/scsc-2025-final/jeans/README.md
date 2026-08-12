---
title: JeanS
event: SCSC 2025 Final
year: 2025
category: rev
difficulty: unknown
tags: [permutation, crackme]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-wargame-problem.git
source_path: SCSC/2025-final/rev/jeans
---

# JeanS

I'm shopping for some jeans but I can't decide which ones I want. Can you
help me choose?

## Context

A reversing crackme themed around choosing jeans — checking the correct
input involves a specific index permutation baked into the binary (see
`generate.py`).

## Files

- `challenge.c`, `Makefile`, `generate.py` — challenge source and build
  files.
- `jeans` — the compiled binary handed to contestants.
- `challenge.yml` — challenge metadata (author, flag, deployment config).
