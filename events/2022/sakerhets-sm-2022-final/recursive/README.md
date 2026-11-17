---
title: Rekursiv
event: Säkerhets-SM 2022 Final
year: 2022
category: rev
difficulty: unknown
tags: [zig, crackme, recursion]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-2022.git
source_path: final/reversing/recursive
---

# Rekursiv

Vi har hittat ett lurigt program som kan berätta om en flagga är korrekt
eller inte men du kommer behöva gräva djupt för att förstå dess
hemligheter. ("We found a tricky program that can tell whether a flag is
correct or not, but you'll have to dig deep to understand its secrets.")

## Context

A crackme written in Zig (`src/main.zig`) whose flag validation relies
on recursion — the "dig deep" hint and the flag itself
(`D0wn_th3_ro4d_1_go!`) point at recursive-descent-style logic being
central to the intended solve.

## Files

- `src/main.zig`, `build.zig`, `Makefile` — challenge source and build
  files.
- `Dockerfile` — builds the binary `recursive` handed to contestants with
  Zig 0.9.1 (CI builds it; not committed).
- `challenge.yml` — challenge metadata (author, flag, deployment config).
