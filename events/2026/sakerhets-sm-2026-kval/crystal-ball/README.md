---
title: Crystal Ball
event: Säkerhets-SM 2026 Kval
year: 2026
category: rev
difficulty: medium
tags: [keygen, cpp]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-problemskapning.git
source_path: 2026-kval/rev/crystal-ball
---

# Crystal Ball

Stare into the crystal ball and tell me what you see.

## Context

A C++ reversing/keygen-style challenge (`crystal-ball.cpp`,
`keygen.cpp`/`.hpp`) — the flag hint ("I_see_3ndless_gl0ry") keeps up the
fortune-telling theme.

## Files

- `crystal-ball.cpp`, `keygen.cpp`, `keygen.hpp`, `Makefile` — challenge
  source and build files.
- `Dockerfile` — builds the binary `crystal-ball` handed to contestants (not
  committed; CI builds it from the source above).
- `GUIDE.md` — author's own challenge writeup.
- `validate.sh` — deployment validation script.
- `challenge.yml` — challenge metadata (author, flag, deployment config).
