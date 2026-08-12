---
title: Gissa Talet
event: Säkerhets-SM 2021 Kval
year: 2021
category: pwn
difficulty: unknown
tags: [lcg, prng]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-2021.git
source_path: kval/pwn-gissa-talet
---

# Gissa Talet

Vi har hittat på ett superkul spel. Klarar du av det? PS. Vissade
klagade på att den första versionen var för lätt så la till dynamisk
svårighet. ("We came up with a super fun game. Can you handle it? PS.
Some people complained the first version was too easy so we added
dynamic difficulty.")

## Context

A "guess the number" pwn/game service whose "random" numbers come from a
linear congruential generator that isn't actually random
(`linear_congruential_generator_n0t_s0_r4ndom`), letting a player predict
future values.

## Files

- `container/` — deployment container (Dockerfile, xinetd config,
  `server.py`).
- `solve.py`, `solve_jonathan.py` — solve scripts.
- `challenge.yml` — challenge metadata (author, flag, deployment config).
