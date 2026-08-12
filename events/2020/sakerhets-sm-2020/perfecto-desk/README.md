---
title: Perfecto Desk
event: Säkerhets-SM 2020
year: 2020
category: web
difficulty: unknown
tags: [sql-injection, php]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-2020.git
source_path: web-perfecto-desk
---

# Perfecto Desk

We run the best customer support desk in the world with an absolutely
perfect track record.

## Context

A SQL injection challenge against a PHP support-ticket app. Per the
author's own solution notes, the intended injection is in the ticket
check flow: `' UNION SELECT 1,(SELECT flag FROM flag),2,3; #`.

## Files

- `src/index.php`, `src/check.php`, `src/db.php`, `src/submit.php` — the
  vulnerable PHP app source.
- `Dockerfile`, `build.sh`, `run.sh`, `run-local.sh` — build/deployment
  files.
- `ORIGINAL_README.md` — author's original problem statement, flag, and
  solution notes, preserved as-is.
