---
title: Unix för dummies
event: Säkerhets-SM 2016
year: 2016
category: misc
difficulty: easy
tags: [unix, shell, grep]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-2016.git
source_path: problems/grep
---

# Unix för dummies

Calle lost his password. Luckily, he'd saved it in a list of passwords.
His username is "carlsven".

## Context

A basic Unix/shell warm-up: SSH into the box and find the right password
in a generated list of passwords via `grep`/basic shell tools. Note the
in-joke — the flavor text names "Calle" as the character who lost his
password.

## Files

- `problem.json` — problem metadata (name, score, flag, category,
  `depends: ["ssh"]`).
- `problem.md` — problem statement (Swedish, shown to contestants).
- `static/generate.py` — generates the password list on the challenge host.
