---
title: Code Cemetery
event: Säkerhets-SM 2019
year: 2019
category: rev
difficulty: unknown
tags: [dead-code-elimination, angr]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-2019.git
source_path: reversing-cemetery
---

# Code Cemetery

Can you traverse the vast cemetery of code and get the flag? Watch out
for ghosts and zombies!

## Context

A reversing challenge buried in a large amount of dead/unreachable code.
Per the author's own solution notes, intended approaches include dead
code removal via `angr` or a custom script (disassemble, script away the
dead code, recompile, decompile), or simply recompiling the disassembly
with maximum optimization to let the compiler strip the dead code before
decompiling again.

## Files

- `challenge.c`, `obfuscate.py`, `generate-flag.py`, `build.sh` —
  challenge source and build files.
- `Dockerfile` — builds the binary `cemetery` handed to contestants (not
  committed; CI builds it from the source above).
- `ORIGINAL_README.md` — author's original problem statement and
  solution notes (Swedish), preserved as-is.
