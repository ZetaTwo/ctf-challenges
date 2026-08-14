---
title: ropably
event: LiveCTF 2025 Quals
year: 2025
category: rev
difficulty: unknown
tags: [rop, obfuscation, angr, ncuts]
authors: [Calle Svensson]
source_repo: https://github.com/Live-CTF/LiveCTF-DEFCON33
source_path: qualifiers/challenges/ropably
---

# ropably

Is this the sweetest obfuscation scheme you have seen this year?
ropably. Can you solve it? ropably not. Will you get a flag if you can
crack a bunch of these in a quick succession? ropably.

## Context

Another "n crackmes" style challenge (sibling of [Cheese and
Crackers](../../2023/livectf-2023-quals/cheese-and-crackers/README.md)
from LiveCTF 2023 Quals). Each of 20 samples takes a 16-character
password checked against 16 conditions, with the checker function
obfuscated by shattering it into basic blocks, splitting those into
small instruction chunks, shuffling the chunks, and driving control flow
between them entirely via a ROP chain (the program swaps its stack
pointer to the chain and `ret`s into it). The reference solution
automatically undoes the ROP-based control-flow obfuscation and hands
the recovered function to angr to solve for the password; a lighter
partial-deobfuscation approach that leans on angr more is also viable.

## Files

- `attempt1/`, `attempt2/` — earlier challenge iterations.
- `challenge/` — challenge source and build files.
- `solution/`, `solution-glenns/` — solve scripts.
