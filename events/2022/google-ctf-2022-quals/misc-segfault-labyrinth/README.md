---
title: Segfault Labyrinth
event: Google CTF 2022 Quals
year: 2022
category: misc
difficulty: unknown
tags: [seccomp, signals, memory-safety]
authors: [Calle Svensson]
source_repo: https://github.com/google/google-ctf
source_path: 2022/quals/misc-segfault-labyrinth
---

# Segfault Labyrinth

Be careful! One wrong turn and the whole thing comes crashing down.

## Context

A misc challenge navigating some kind of "labyrinth" where the mechanic
is built around triggering (and surviving/using) segmentation faults —
the challenge binary is paired with a `seccomp-bpf.h` policy and a
`prologue.S`, suggesting signal handling and memory-protection games are
core to the intended solve path.

## Files

- `challenge/` — challenge source (`challenge.c`, `prologue.S`,
  `seccomp-bpf.h`), `Dockerfile`, prebuilt `challenge`/`challenge-debug`
  binaries.
- `healthcheck/` — deployment healthcheck.
- `attachments/` — files handed to contestants.
- `solution/` — solve script.
