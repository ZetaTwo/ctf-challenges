---
title: Durins Dörrar
event: Säkerhets-SM 2021 Kval
year: 2021
category: rev
difficulty: unknown
tags: [lord-of-the-rings, crackme]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-2021.git
source_path: kval/rev-durins-dorrar
---

# Durins Dörrar

Brödraskapet når fram till Durins Dörrar, men hur ska de ta sig in? En
inskription syns på väggen - Det låter som en gåta. ("The Fellowship
reaches Durin's Doors, but how will they get in? An inscription is
visible on the wall - it sounds like a riddle.")

## Context

A reversing crackme (binary named `speak_friend_and_enter`, referencing
the Doors of Durin's riddle from Lord of the Rings), part of the author's
LOTR-themed series in this event (see also
[Isengård](../rev-isengard/README.md) and
[Barad-dûr](../rev-barad-dur/README.md)).

## Files

- `speak_friend_and_enter.c`, `Makefile` — challenge source and build
  files.
- `speak_friend_and_enter` — the compiled binary handed to contestants.
- `solution.md` — author's solution notes.
- `challenge.yml` — challenge metadata (author, flag, deployment config).
