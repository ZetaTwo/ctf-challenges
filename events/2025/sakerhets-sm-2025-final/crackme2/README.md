---
title: Crackme 2
event: Säkerhets-SM 2025 Final
year: 2025
category: rev
difficulty: easy
tags: [crackme, obfuscation]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-problemskapning.git
source_path: 2025-final/rev/crackme2
---

# Crackme 2

I forgot my password again but I remember that I used this other tool to
check if it is correct. Can you help me recover it?

## Context

The sequel to [Crackme 1](../../sakerhets-sm-2025-kval/crackme1/README.md)
from this event's Kval stage — this time with the check logic run
through an obfuscation pass (`src/encrypt-obf.c`/`encrypt-obf2.c`) on
top of the base encryption (`src/encrypt.c`/`.h`), per the flag hint
("b1t_bY_biT_littl3_by_Little").

## Files

- `src/crackme.c`, `src/encrypt.c`/`.h`, `src/encrypt-obf.c`,
  `src/encrypt-obf2.c`, `src/generate.py`, `Makefile` — challenge source
  and build files.
- `crackme2` — the compiled binary handed to contestants.
- `solve-zetatwo.py` — author's own solve script.
- `challenge.yml` — challenge metadata (author, flag, deployment config).
