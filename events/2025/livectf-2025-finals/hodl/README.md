---
title: Hodl
event: LiveCTF 2025 Finals
year: 2025
category: rev
difficulty: unknown
tags: [optimization, algorithms, maximum-subarray, kadane]
authors: [Calle Svensson]
source_repo: https://github.com/Live-CTF/LiveCTF-DEFCON33
source_path: finals/challenges/hodl
---

# Hodl

Another entry in the "optimize me" family (alongside [The
Way](../../2023/livectf-2023-finals/the-way/README.md) from LiveCTF 2023
Finals and [Hercules](../../2024/livectf-2024-finals/hercules/README.md)
from LiveCTF 2024 Finals). The metadata in the source repo was left as
unfilled template text, but the binary and solve script make the design
clear.

## Context

The binary derives an RC4 key from the maximum-subarray-sum ("best time
to buy and sell a stock") of an embedded data array, using a naive
O(n^3) brute-force search over all `(start, end)` pairs — over a dataset
large enough that this never finishes in time. The intended solve is to
recognize the computation and reimplement it with Kadane's algorithm
(O(n)) to derive the same key fast enough to decrypt and print the flag.

## Files

- `challenge/` — challenge source and build files.
- `solution-josh/` — solve script.
