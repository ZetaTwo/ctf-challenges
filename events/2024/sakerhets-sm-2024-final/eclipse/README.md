---
title: Eclipse
event: Säkerhets-SM 2024 Final
year: 2024
category: rev
difficulty: unknown
tags: [graph, rc4, obfuscation]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-problemskapning.git
source_path: 2024-final/reversing/eclipse
---

# Eclipse

You took a wrong turn and suddenly you find yourself lost in a place
where you can't see anything. Can you make it out?

## Context

A reversing challenge modeled as graph traversal through a "dark" node
graph (`generate-graph.py`, `node.c.j2`/`node.h.j2`), where nodes are
RC4-encrypted (`rc4.c`/`.h`, `encrypt-nodes.py`) and the compiled/encrypted
binary (`challenge.enc.elf`) has to be worked through to "find your way
out" and recover the flag.

## Files

- `challenge.c`, `traversal.c`/`.h`, `node.c.j2`/`.h.j2`, `flag.c.j2`/`.h.j2`,
  `rc4.c`/`.h`, `Makefile` — challenge source and build files (Jinja2
  templates used for generation).
- `generate-graph.py`, `encrypt-nodes.py` — build/generation scripts.
- `challenge.enc.elf` — the compiled, encrypted binary handed to
  contestants.
- `old/` — an earlier draft/prototype version of the challenge (own
  `challenge.yml` with placeholder title/flag), kept as-is.
- `challenge.yml` — challenge metadata (author, flag, deployment config).
