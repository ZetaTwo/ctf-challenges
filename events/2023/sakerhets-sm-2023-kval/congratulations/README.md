---
title: Congratulations
event: Säkerhets-SM 2023 Kval
year: 2023
category: rev
difficulty: easy
tags: [javascript, web-crackme, scam-page]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-2023.git
source_path: kval/reversing/congratulations
---

# Congratulations

Wow! Kolla! Helt sjukt ju! Du har vunnit ett pris! ("Wow! Look! Totally
crazy! You've won a prize!")

## Context

A tongue-in-cheek "you're the 999,999th visitor, you won!" scam-page
crackme — the flag is found by reversing the obfuscated client-side
JavaScript (`congratulations.js`) behind the page. Followed up by
[Condolences](../../sakerhets-sm-2023-final/congratulations/README.md)
in the same event's Final stage.

## Files

- `src/` — challenge source (`congratulations.js`, `index.html`,
  `999999th-visitor-you-won.gif`, `generate.py`).
- `Dockerfile`, `Makefile` — build/deployment files.
- `challenge.yml` — challenge metadata (author, flag, deployment config).
