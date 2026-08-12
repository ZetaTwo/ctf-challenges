---
title: The Way
event: LiveCTF 2023 Finals
year: 2023
category: rev
difficulty: unknown
tags: [optimization, algorithms]
authors: [Calle Svensson]
source_repo: https://github.com/Live-CTF/LiveCTF-DEFCON31
source_path: finals/challenges/the-way
---

# The Way

I am lost. I think I need to take a moment to remember where I was going.
Don't distrurb me. I will remember any moment.

## Context

A traditional "optimize me" challenge. The binary calculates a table of
shortest paths between graph nodes using a naive, unmemoized recursive
algorithm, then derives a decryption key from that table — it will never
finish before running out of time or memory as-is. Competitors had to
identify the calculation (Floyd-Warshall) and reimplement it efficiently
(e.g. with dynamic programming) to derive the key and decrypt the flag in
time.

## Files

- `challenge/` — challenge source (`src/challenge.c`, RC4 implementation,
  key/flag encryption script, server template), `Dockerfile`, `build.sh`.
- `solution/` — solve script and its Python environment (`Pipfile`,
  `requirements.txt`).
