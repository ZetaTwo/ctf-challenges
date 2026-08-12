---
title: Birthday Card
event: Säkerhets-SM 2021 Final
year: 2021
category: pwn
difficulty: unknown
tags: [heap]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-2021.git
source_path: final/pwn-birthday-card
---

# Birthday Card

Panik! Your friend's birthday is tomorrow and you have still not managed
to get a birthday card for them. Luckily, you can use this super handy
tool to generate one for them. Kalm.

## Context

A pwn challenge built around a birthday-card generator service.

## Files

- `birthday-card.c`, `Makefile` — challenge source and build files.
- `container/` — deployment container (Dockerfile, xinetd config, binary).
- `solve-zetatwo.py` — author's own solve script.
- `challenge.yml` — challenge metadata (author, flag, deployment config).
