---
title: Superhemliga klubben
event: Säkerhets-SM 2016
year: 2016
category: web
difficulty: easy
tags: [sql-injection]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-2016.git
source_path: problems/sqli
---

# Superhemliga klubben

Someone started the super-secret club for secret things. Unfortunately
you're not allowed to join. They've put up a page where they share secrets
with each other — can you get in anyway?

## Context

A basic SQL injection challenge ("SQL injection 101" per the author's own
solution notes) against a PHP login page backed by SQLite.

## Files

- `problem.json` — problem metadata (name, score, flag, category).
- `problem.md` — problem statement (Swedish, shown to contestants).
- `solution/solution.md` — author's solution notes.
- `static/` — PHP app source and SQLite database.
