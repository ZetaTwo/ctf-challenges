---
title: Kodlås
event: Säkerhets-SM 2021 Kval
year: 2021
category: rev
difficulty: unknown
tags: [verilog, hardware, keypad]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-2021.git
source_path: kval/rev-kodlas
---

# Kodlås

Vi har hittat en låst dörr med ett kodlås. Lyckligtvis har vi även hittat
ritningar över kodlåset. Kan du hitta koden som låser upp dörren? ("We
found a locked door with a code lock. Luckily we also found the
schematics for the lock. Can you find the code that unlocks the door?")

Note: the flag doesn't follow the usual format — it's `SSM{<the code>}`,
e.g. `SSM{123456}`.

## Context

A hardware-reversing challenge: the lock is defined as a Verilog design
(`kodlas.v`) targeting an iCEBreaker FPGA (`icebreaker.pcf`), which
contestants need to read to derive the unlock code from the provided
keypad image.

## Files

- `kodlas.v`, `kodlas.cpp`, `icebreaker.pcf`, `Makefile` — challenge
  source and build files.
- `keypad.png` — the keypad image handed to contestants.
- `challenge.yml` — challenge metadata (author, flag, deployment config).
