---
title: Huvud, axlar, knä & tå
event: Säkerhets-SM 2016
year: 2016
category: forensics
difficulty: easy
tags: [polyglot, zip, png]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-2016.git
source_path: problems/zip
---

# Huvud, axlar, knä & tå

A PNG/ZIP polyglot file.

## Context

The provided image is simultaneously a valid PNG and a valid ZIP archive
(PNG is read from the front, ZIP from the back), concatenated together —
any ZIP reader can extract the hidden flag file appended after the image
data.

## Files

- `problem.json` — problem metadata (name, score, flag, category).
- `problem.md` — problem statement (Swedish, shown to contestants).
- `solution/solution.md` — author's solution notes.
- `secret/` — author's build script and original source image; the
  `Dockerfile` runs it to build the polyglot `static/mora.png` handed to
  contestants.
