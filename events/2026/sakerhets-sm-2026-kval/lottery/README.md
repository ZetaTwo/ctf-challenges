---
title: Lottery
event: Säkerhets-SM 2026 Kval
year: 2026
category: rev
difficulty: easy
tags: [javascript, web, prng]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-problemskapning.git
source_path: 2026-kval/rev/lottery
---

# Lottery

Are you feeling lucky, punk?

## Context

An easy reversing challenge deployed as a small website (`index.html`,
`lottery.js`) — the client-side JavaScript "lottery" logic needs to be
reverse engineered to win (flag hint: "w0w_that_iz_s0_lucky").

## Files

- `index.html`, `lottery.js`, `Dockerfile` — the deployed web app.
- `generate.py` — build/generation script.
- `GUIDE.md` — author's own challenge writeup.
- `challenge.yml` — challenge metadata (author, flag, deployment config).
