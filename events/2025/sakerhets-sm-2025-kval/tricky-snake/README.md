---
title: Tricky Snake
event: Säkerhets-SM 2025 Kval
year: 2025
category: rev
difficulty: unknown
tags: [python, crackme]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-problemskapning.git
source_path: 2025-kval/rev/tricky-snake
---

# Tricky Snake

The snake asks you for the secret password. Beware though, she is very
tricky.

## Context

A Python-based crackme (`tricky.py`) — the flag hint
("oh_no_my_sssecret_ssstasssh") keeps up the snake theming.

## Files

- `generate.py`, `Makefile`, `Dockerfile` — build files for the handout
  `tricky.py` (random key, so each build differs from the original).
- `solve-mosu.py` — a tester's solve script (written against the original
  handout).
- `solve-ci.py` — CI solver that extracts the key from any generated
  handout.
- `challenge.yml` — challenge metadata (author, flag, deployment config).
