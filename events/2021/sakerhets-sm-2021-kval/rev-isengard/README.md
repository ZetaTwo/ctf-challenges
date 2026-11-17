---
title: Isengård
event: Säkerhets-SM 2021 Kval
year: 2021
category: rev
difficulty: unknown
tags: [lord-of-the-rings]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-2021.git
source_path: kval/rev-isengard
---

# Isengård

Med Enternas hjälp lyckas hjältarna inta Isengård. Nu konfronteras de av
Saruman själv! ("With the Ents' help the heroes manage to take Isengard.
Now they're confronted by Saruman himself!")

## Context

A reversing crackme, part of a Lord-of-the-Rings-themed series of
challenges by the author in this event (see also [Barad-dûr](../rev-barad-dur/README.md)
and [Durin's Doors](../rev-durins-dorrar/README.md)).

## Files

- `saruman.c`, `generate.py`, `Makefile` — challenge source and build
  files.
- `Dockerfile` — builds the binary `saruman` handed to contestants (not
  committed; CI builds it from the source above).
- `solution.md` — author's solution notes.
- `challenge.yml` — challenge metadata (author, flag, deployment config).
