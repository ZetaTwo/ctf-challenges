---
title: Hercules
event: LiveCTF 2024 Finals
year: 2024
category: rev
difficulty: unknown
tags: [optimization, algorithms, levenshtein]
authors: [Calle Svensson]
source_repo: https://github.com/Live-CTF/LiveCTF-DEFCON32
source_path: finals/challenges/hercules
---

# Hercules

The program will, in theory, eventually print the flag. Do you have
enough time to wait or do you need to step up and be a hero?

## Context

Another "optimize me" challenge (a sibling of [The
Way](../../2023/livectf-2023-finals/the-way/README.md) from LiveCTF 2023
Finals). The binary computes Levenshtein (edit) distances for a sequence
of string pairs with a naive, unmemoized recursive algorithm, then derives
a decryption key from the results — as shipped, it never finishes before
running out of time or memory. Competitors had to recognize the
computation and reimplement it with memoization/dynamic programming to
derive the key fast enough to decrypt the flag.

## Files

- `challenge/` — challenge source and build files.
- `solution/`, `solution-josh/` — solve scripts.
