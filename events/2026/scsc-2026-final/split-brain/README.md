---
title: Split Brain
event: SCSC 2026 Final
year: 2026
category: rev
difficulty: unknown
tags: [custom-architecture, emulator, rust]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-wargame-problem.git
source_path: SCSC/2026-final/rev/split-brain
---

# Split Brain

Will you split the Split Brain or will it split your brain?

## Context

A custom-CPU reversing challenge: the binary (written in Rust) implements
a "Ring-16 v5" custom instruction-set architecture with a nibble-scrambled
binary encoding (see `ARCHITECTURE.md` for the full spec), plus an
assembler (`assembler.py`) and sample programs (`programs/*.asm`,
including `flag_checker.asm`). Competitors need to understand the
scrambled instruction encoding and the flag-checking program to recover
the flag.

## Files

- `src/` — the Rust CPU/emulator implementation.
- `programs/` — sample assembly programs for the custom architecture.
- `assembler.py` — assembler for the custom ISA.
- `ARCHITECTURE.md`, `GUIDE.md` — author's own architecture spec and
  challenge writeup.
- `Makefile`, `Dockerfile` — build the binary `build/split-brain` handed to
  contestants with the original toolchain (Rust nightly-2026-01-28); CI
  builds it, not committed.
- `challenge.yml` — challenge metadata (author, flag, deployment config).
