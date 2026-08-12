---
title: Spion mot Spion
event: Säkerhets-SM 2016
year: 2016
category: web
difficulty: easy
tags: [http-headers, user-agent]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-2016.git
source_path: problems/useragent
---

# Spion mot Spion

The counter-espionage operation is proceeding as planned — we've found the
red team's secret base. Unfortunately they've locked the place down and
only red team members can get in. Can you get into the base?

## Context

An HTTP-header-based access-control challenge: the server gates access
based on the `User-Agent` header (or similar), and spoofing it as a "red
team" client gets you in.

## Files

- `problem.json` — problem metadata (name, score, flag, category).
- `problem.md` — problem statement (Swedish, shown to contestants).
- `static/index.php` — the gated page.
