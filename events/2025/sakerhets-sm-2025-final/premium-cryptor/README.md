---
title: Premium Cryptor
event: Säkerhets-SM 2025 Final
year: 2025
category: pwn
difficulty: easy
tags: [encryption, memory-corruption]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-problemskapning.git
source_path: 2025-final/pwn/premium-cryptor
---

# Premium Cryptor

A hot new encryption program has just been released. Do you want to try
it out?

## Context

An easy pwn challenge around an "encryption program" service — the flag
hint ("what_1s_a_funct1on_dom4in") suggests the bug involves passing
unexpected/out-of-domain input to a function.

## Files

- `challenge.c`, `Makefile` — challenge source and build files.
- `container/` — deployment container; its `Dockerfile` builds the handout
  binary `chall` from `challenge.c` (CI builds it; not committed).
- `solve-zetatwo.py`, `solve-ntomsic.py` — solve scripts.
- `challenge.yml` — challenge metadata (author, flag, deployment config).
