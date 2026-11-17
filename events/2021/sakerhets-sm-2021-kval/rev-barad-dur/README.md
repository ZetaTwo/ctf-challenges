---
title: Barad-dûr
event: Säkerhets-SM 2021 Kval
year: 2021
category: rev
difficulty: unknown
tags: [lord-of-the-rings, crackme]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-2021.git
source_path: kval/rev-barad-dur
---

# Barad-dûr

Mitt i slaget landar ett stort monster. På den rider den fruktade
Häxmästaren av Angmar. Hur ska våra hjältar klara detta? ("In the middle
of the battle a huge monster lands. Riding it is the dreaded Witch-king
of Angmar. How will our heroes manage this?")

## Context

A reversing crackme (binary named `witch_king_of_angmar`), part of the
author's Lord-of-the-Rings-themed series in this event (see also
[Isengård](../rev-isengard/README.md) and [Durin's
Doors](../rev-durins-dorrar/README.md)).

## Files

- `witch_king_of_angmar.c`, `generate.py`, `Makefile` — challenge source
  and build files.
- `Dockerfile` — builds the binary `witch_king_of_angmar` handed to contestants (not
  committed; CI builds it from the source above).
- `solve.py`, `solution.md` — author's solve script and solution notes.
- `challenge.yml` — challenge metadata (author, flag, deployment config).
