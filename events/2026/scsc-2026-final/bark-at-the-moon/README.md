---
title: Bark at the Moon
event: SCSC 2026 Final
year: 2026
category: rev
difficulty: medium
tags: [crackme, lua, rc4, embedded-interpreter]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-wargame-problem.git
source_path: SCSC/2026-final/rev/bark-at-the-moon
---

# Bark at the Moon

Screams break the silence / Waking from the dead of night / Vengeance is
boiling / He's returned to kill the light (oh yeah, it's a crackme btw).

## Context

A standard crackme in structure, but the actual flag validation is done
by an embedded Lua interpreter running Lua bytecode inside the binary,
which in turn calls out to an RC4 decryption routine. Solving it means
extracting and disassembling the embedded Lua bytecode, understanding the
RC4 usage, and inverting the whole chain to compute the flag.

## Files

- `src/` — challenge source (`challenge.c`/`.lua`, `rc4.c`/`.h`,
  `hex.c`/`.h`), `Makefile`, `generate.py`.
- `Dockerfile` — builds the binary `challenge` handed to contestants (Lua
  5.5.0 + luamin; CI builds it, not committed).
- `GUIDE.md` — author's own challenge writeup (category, difficulty,
  intended solution).
- `validate.sh` — deployment validation script.
- `challenge.yml` — challenge metadata (author, flag, deployment config).
