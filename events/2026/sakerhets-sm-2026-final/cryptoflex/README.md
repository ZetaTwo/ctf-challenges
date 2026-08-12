---
title: CryptoFlex 3000
event: Säkerhets-SM 2026 Final
year: 2026
category: crypto
difficulty: medium
tags: [parameter-tampering]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-problemskapning.git
source_path: 2026-final/crypto/cryptoflex
---

# CryptoFlex 3000

Try out our new amazing encryption tool which allows for excellent
parameter flexibility.

## Context

A crypto service challenge whose "flexible" configurable encryption
parameters are themselves the vulnerability — the flag hint
("s0_fleX1bl3_1t_b3nds_ar0und_4nd_br3aks") points at exploiting that
flexibility to break the scheme.

## Files

- `src/server.py`, `Dockerfile` — challenge source and deployment.
- `solve.py`, `elmer_solve.py` — solve scripts.
- `challenge.yml` — challenge metadata (author, flag, deployment config).
