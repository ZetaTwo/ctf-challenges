---
title: Pro Gamer 2
event: SCSC 2026 Final
year: 2026
category: rev
difficulty: unknown
tags: [gameboy, retro, rom]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-wargame-problem.git
source_path: SCSC/2026-final/rev/pro-gamer-2
---

# Pro Gamer 2

Are you tired of all these new modern games being so easy to beat? Check
out this old school release and show that you are a retro pro gamer.

## Context

A Game Boy ROM (`challenge.gb`) reversing challenge — the flag is checked
inside actual Game Boy game logic (see `src/checker.c`, `src/game_data.c`,
`src/flag_data.c`), built with GBDK and playable/debuggable in an emulator
like mGBA.

## Files

- `src/`, `include/` — challenge source (built with GBDK).
- `challenge.gb` — the compiled ROM handed to contestants.
- `gen_flag.py` — flag/data generation script.
- `solve-aali.lua` — a tester's solve script (Lua, likely an mGBA script).
- `ORIGINAL_README.md` — author's original dev notes (GBDK/mGBA download
  links), preserved as-is.
- `challenge.yml` — challenge metadata (author, flag, deployment config).
