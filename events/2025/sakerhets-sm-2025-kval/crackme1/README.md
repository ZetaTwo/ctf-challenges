---
title: Crackme 1
event: Säkerhets-SM 2025 Kval
year: 2025
category: rev
difficulty: unknown
tags: [crackme]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-problemskapning.git
source_path: 2025-kval/rev/crackme1
---

# Crackme 1

I forgot my password but I remember that I used this tool to check if it
is correct. Can you help me recover it?

## Context

A straightforward reversing crackme, first of two "Crackme" challenges
by the author in this event's cycle — see also
[Crackme 2](../../sakerhets-sm-2025-final/crackme2/README.md) from the
Final stage.

## Files

- `src/crackme.c`, `src/generate.py`, `Makefile` — challenge source and
  build files.
- `Dockerfile` — builds the binary `crackme1` handed to contestants (not
  committed; CI builds it from the source above).
- `challenge.yml` — challenge metadata (author, flag, deployment config).
