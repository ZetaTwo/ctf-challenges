---
title: Spy Game
event: Säkerhets-SM 2021 Kval
year: 2021
category: misc
difficulty: unknown
tags: [gameboy, signal-analysis]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-2021.git
source_path: kval/misc-spy-game
---

# Spy Game

Vi har lyckats avlyssna en hacker som satt och spelade på någon slags
gammal spelkonsol. Nu behöver vi din hjälp att ta reda på vad som
spelades. ("We managed to eavesdrop on a hacker who was playing some kind
of old game console. Now we need your help figuring out what was being
played.")

## Context

A Game Boy homebrew game (built with GBDK, see `rom/`) whose LCD signal
was captured during play (`spy-game.csv.gz`, `spy-game.dsl` — a logic
analyzer capture); contestants need to reconstruct what was on screen
from the captured signal (flag hint: `GAMEBOY_LCD_FUN`).

## Files

- `rom/` — the Game Boy game source (built with GBDK) and compiled
  `spy-game.gb`.
- `spy-game.csv.gz`, `spy-game.dsl` — the captured LCD signal handed to
  contestants.
- `solve.py` — solve script.
- `challenge.yml` — challenge metadata (author, flag, deployment config).
