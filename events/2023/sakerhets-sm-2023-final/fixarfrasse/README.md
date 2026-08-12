---
title: Fixar-Frasse
event: Säkerhets-SM 2023 Final
year: 2023
category: web
difficulty: unknown
tags: [bug-fixing, php, patching]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-2023.git
source_path: final/web/fixarfrasse
---

# Fixar-Frasse

Krösus sork har beordrat Fixar-Frasse att laga hans nya hemsida men han
behöver lite hjälp. Ladda ner koden, patcha buggarna utan att förstöra
någon funktionalitet och ladda upp den för att få flaggor. Om du lagar
hälften av buggarna utan att ta sönder något får du en flagga. Om du
lagar alla buggar får du en till flagga. ("Krösus Sork has ordered
Fixar-Frasse to fix his new website but he needs some help. Download the
code, patch the bugs without breaking any functionality, and upload it
to get flags. If you fix half the bugs without breaking anything you get
one flag. If you fix all the bugs you get another flag.")

## Context

An unusual "reverse CTF" web challenge: instead of finding a
vulnerability, contestants download vulnerable PHP source, patch the
bugs themselves, and upload the fix — scored by how many bugs got fixed
without regressing functionality. Fully solving it also unlocks the
companion bonus flag [Krösus Sork](../krosus-sork/README.md).

## Files

- `src/` — the vulnerable PHP app source handed to contestants.
- `Dockerfile`, `Makefile` — build/deployment files.
- `solve-zetatwo/` — author's own patched solution.
- `challenge.yml` — challenge metadata (author, flag, deployment config).
