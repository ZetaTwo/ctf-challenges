---
title: Snakepit
event: Säkerhets-SM 2024 Kval
year: 2024
category: rev
difficulty: unknown
tags: [python, bytecode]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-problemskapning.git
source_path: 2024-kval/reversing/snakepit
---

# Snakepit

Let's go on an adventure to find some hidden treasures.

## Context

A reversing challenge built around a Python program (`challenge.py`,
built/obfuscated via `generate.py`/`build.sh`) — the flag hint
("th4t_bel0ngs_1n_a_mus3um") suggests an Indiana-Jones-style framing of
the "adventure" for finding the flag inside the script/bytecode.

## Files

- `generate.py`, `build.sh`, `Dockerfile` — build scripts for the handout
  `challenge.py` (random keys, so each build differs from the original).
- `solve-ntomsic.py` — a tester's solve script (written against the
  original handout).
- `solve-ci.py` — CI solver that peels the layers of any generated handout.
- `challenge.yml` — challenge metadata (author, flag, deployment config).
