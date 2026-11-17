---
title: Obf the Shelf
event: LiveCTF 2025 Finals
year: 2025
category: rev
difficulty: unknown
tags: [crackme, obfuscation]
authors: [Calle Svensson]
source_repo: https://github.com/Live-CTF/LiveCTF-DEFCON33
source_path: finals/challenges/obf-the-shelf
---

# Obf the Shelf

My crackme was a little bit too simple so I used this obfuscator I found.

## Context

A simple crackme that checks the input one character at a time, but out
of order, compiled with the
[obfus.h](https://github.com/DosX-dev/obfus.h) obfuscator. As with the
author's other crackmes in this archive ([Lost on the
Ocean](../../2024/livectf-2024-finals/lost-on-the-ocean/README.md), [The
Way](../../2023/livectf-2023-finals/the-way/README.md)), instruction
counting is the intended solve path.

## Files

- `challenge/` — challenge source and build files.
- `solution-glenns/` — `solve.py`, a tester's dynamic recovery (times wine
  runs of patched binaries), and `solve-ci.py`, the CI solver that recovers
  the same flag from check.c's invertible per-byte tests, submits it, and
  runs `./submitter` in the shell the server drops.
