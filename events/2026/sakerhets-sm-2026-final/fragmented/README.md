---
title: Fragmented
event: Säkerhets-SM 2026 Final
year: 2026
category: rev
difficulty: hard
tags: [rust, elf, wasm, obfuscation]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-problemskapning.git
source_path: 2026-final/rev/fragmented
---

# Fragmented

I dropped my flag checker and it broke into several pieces. I glued them
together with some iron oxide to make it whole again. Please try it out
to see that it is still working.

## Context

A hard reversing challenge whose flag-checking logic is split across
multiple modules (`modules/module1.c`–`module8.c`) and glued together
("iron oxide" — a nod to Rust, `src/main.rs`, `Cargo.toml`) plus a WASM
component per the flag hint ("eXcit1inG_0x1de_and_WASMT1M3"), reassembled
via `generator.c` into the final binary.

## Files

- `modules/` — the fragmented C modules.
- `src/main.rs`, `Cargo.toml`/`.lock`, `.cargo/config.toml` — the Rust
  component.
- `generator.c`, `Makefile` — build/assembly files.
- `build/fragmented` — the compiled binary handed to contestants.
- `GUIDE.md` — author's own challenge writeup.
- `validate.sh` — deployment validation script.
- `challenge.yml` — challenge metadata (author, flag, deployment config).
