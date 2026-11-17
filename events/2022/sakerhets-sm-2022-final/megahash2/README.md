---
title: Megahash2
event: Säkerhets-SM 2022 Final
year: 2022
category: rev
difficulty: unknown
tags: [javascript, hashing, sequel]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-2022.git
source_path: final/reversing/megahash2
---

# Megahash2

De verkar ha uppgraderat säkerheten på inloggningen denna gång. Kan du
hjälpa oss att få tag i lösenordet igen? ("They seem to have upgraded the
login security this time. Can you help us get the password again?")

## Context

The sequel to [Megahash](../../sakerhets-sm-2022-kval/megahash/README.md)
from the Kval stage of the same event — same underlying flag
(`th3_MEGAHASH_m3ga_c00l`), but with the login's hashing/security
"upgraded", served over HTTPS this time. Involves reversing a
JavaScript-based hash function (see the `.js.tpl` templates and
`generate_parameters.py`).

## Files

- `challenge.js.tpl`, `megahash.js.tpl`, `build.js.tpl`, `build.py`,
  `generate_parameters.py`, `Makefile` — challenge source and build
  files. `generate_parameters.py` is a pure-Python port of the original
  `generate_parameters.sage` (in git history), so building needs no
  SageMath. Each build draws a fresh matrix.
- `container/` — deployment container (Dockerfile, nginx config); its build
  stage generates the page script `html/megahash.js`, which is also the
  handout.
- `solution.js.tpl` — author's inverse; `build.py` emits `solution.js`
  from it alongside each build.
- `solve-ci.js` — CI solver: inverts the hash using only the handout
  `megahash.js`.
- `solve-jonathan/` — a tester's solve scripts/notes (against the original
  handout).
- `challenge.yml` — challenge metadata (author, flag, deployment config).
