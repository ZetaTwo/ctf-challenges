---
title: Character Generator
event: Säkerhets-SM 2026 Kval
year: 2026
category: rev
difficulty: medium
tags: [python, rpg, crackme]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-problemskapning.git
source_path: 2026-kval/rev/character-generator
---

# Character Generator

Let's play an RPG game. You can use this code to quickly generate your
character.

## Context

A medium-difficulty reversing challenge framed as an RPG
character-generator tool (`character.py`), with the flag logic tied into
an encryption step (`encrypt.py`).

## Files

- `character.py`, `encrypt.py` — the files handed to contestants.
- `GUIDE.md` — author's own challenge writeup.
- `validate.sh` — deployment validation script.
- `challenge.yml` — challenge metadata (author, flag, deployment config).
