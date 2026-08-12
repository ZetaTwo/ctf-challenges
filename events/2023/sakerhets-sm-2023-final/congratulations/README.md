---
title: Condolences
event: Säkerhets-SM 2023 Final
year: 2023
category: rev
difficulty: unknown
tags: [javascript, web-crackme, scam-page]
authors: [Calle Svensson, Jonathan Lööv]
source_repo: git@github.com:Kodsport/sakerhetssm-2023.git
source_path: final/reversing/congratulations
---

# Condolences

Den här challen verkar lite bekant... ("This challenge seems a little
familiar...")

## Context

Co-authored with Jonathan Lööv. The final-stage sequel to
[Congratulations](../../sakerhets-sm-2023-kval/congratulations/README.md)
from the same event's Kval stage — same "you won a prize" scam-page
premise (see `999999th-visitor-you-won.gif`), reversing obfuscated
client-side JavaScript (`congratulations.js`) to find the flag, but
retitled "Condolences" here and (per the flavor text) built to feel
familiar to anyone who solved the Kval version.

## Files

- `src/` — challenge source (`congratulations.js`, `index.html`,
  `generate.py`).
- `Dockerfile`, `Makefile` — build/deployment files.
- `challenge.yml` — challenge metadata (authors, flag, deployment
  config).
