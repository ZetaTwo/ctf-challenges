---
title: The Colours and the Shapes
event: Säkerhets-SM 2020
year: 2020
category: web
difficulty: unknown
tags: [php, lfi, filter-chain]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-2020.git
source_path: web-colour-and-shape
---

# The Colours and the Shapes

Look I made a super pretty website about my favourite interests. Go have
a look!

## Context

A PHP local-file-inclusion challenge — per the author's own solution
notes, the flag is retrieved via a PHP filter-chain path traversal
against `img/gallery/view.php` (`php://filter/convert.base64-encode`) to
read and base64-leak `index.php`'s own source.

## Files

- `src/index.php`, `src/shapes.php`, `src/colours.php` — the vulnerable
  PHP app source.
- `Dockerfile`, `build.sh`, `run.sh`, `run-local.sh` — build/deployment
  files.
- `ORIGINAL_README.md` — author's original problem statement, flag, and
  solution notes, preserved as-is.
