---
title: Ded snek
event: Säkerhets-SM 2019
year: 2019
category: rev
difficulty: unknown
tags: [python, decompilation]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-2019.git
source_path: reversing-ded-snek
---

# Ded snek

We found ded snek on street plehs halp!

## Context

A Python-reversing challenge — contestants decompile the distributed
`dedsnek` binary (a compiled Python script, not the `.py` source) with a
tool like `uncompyle` and reverse the recovered Python code, per the
author's own solution notes.

## Files

- `dedsnek.py`, `generate_flag.py`, `build.sh` — challenge source and
  build script.
- `ORIGINAL_README.md` — author's original problem statement and
  solution notes (Swedish), preserved as-is.

Note: the compiled `dedsnek` binary handed to contestants (referenced in
the original README) isn't present in the source repo.
