---
title: Flag Generator
event: Säkerhets-SM 2024 Kval
year: 2024
category: rev
difficulty: unknown
tags: [optimization, fibonacci]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-problemskapning.git
source_path: 2024-kval/reversing/flag-generator
---

# Flag Generator

We bought this program in some budget website. They claimed it would
generate a flag if you run it but it seems awfully slow. Can you fix it?

## Context

Another entry in the author's "optimize me" family of rev challenges (cf.
[The Way](../../../2023/livectf-2023-finals/the-way/README.md), [Hercules](../../../2024/livectf-2024-finals/hercules/README.md),
[Optimys](../../../2025/scsc-2025-final/optimys/README.md)) — the flag
generator relies on a naive Fibonacci-style computation
(`fib.c`/`fib-ref.c`) that's far too slow as shipped; contestants need to
identify and speed up the computation to actually get the flag out in
reasonable time.

## Files

- `challenge.c`, `encryptor.c`, `fib.c`, `fib-ref.c`, `Makefile` —
  challenge source and build files (`encryptor` emits the encrypted flag as
  `flag.c` during the build).
- `Dockerfile` — builds the binary `flag-generator` handed to contestants (not
  committed; CI builds it from the source above).
- `tester.c` — author's test harness.
- `challenge.yml` — challenge metadata (author, flag, deployment config).
