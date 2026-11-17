---
title: Megahash
event: Säkerhets-SM 2022 Kval
year: 2022
category: rev
difficulty: unknown
tags: [javascript, hashing]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-2022.git
source_path: kval/reversing/megahash
---

# Megahash

Vi har lyckats få åtkomst till en hemlig admin-panel men den är skyddad
av ett lösenord. Kan du knäcka lösenordet åt oss? ("We managed to get
access to a secret admin panel but it's protected by a password. Can you
crack the password for us?")

## Context

A reversing challenge centered on a JavaScript-based password hash (see
`megahash.js.tpl`) that has to be understood and inverted/cracked to log
in. Followed up by [Megahash2](../../sakerhets-sm-2022-final/megahash2/README.md)
in the same event's Final stage.

## Files

- `challenge.js.tpl`, `megahash.js.tpl`, `build.js.tpl`, `build.py`,
  `Makefile` — challenge source and build files.
- `container/` — deployment container (Dockerfile); its build stage
  generates the page script `html/megahash.js`, which is also the handout.
- `solution.js.tpl` — author's inverse; `build.py` emits `solution.js`
  from it alongside each build.
- `solve-ci.js` — CI solver: inverts the hash using only the handout
  `megahash.js`.
- `challenge.yml` — challenge metadata (author, flag, deployment config).
