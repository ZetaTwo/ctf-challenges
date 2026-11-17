---
title: The Big Bad Tables
event: Säkerhets-SM 2021 Final
year: 2021
category: crypto
difficulty: unknown
tags: [aes, white-box-crypto]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-2021.git
source_path: final/crypto-whitebox
---

# The Big Bad Tables

We captured the agent but they managed to encrypt the intel with this
program. Can you get the information back for us?

## Context

A white-box AES challenge: the encryption is implemented via precomputed
lookup tables (`aes_whitebox_template.py`) rather than a normal key
schedule, so the key must be extracted by analyzing the tables themselves
rather than the input/output behavior alone.

## Files

- `aes.py`, `aes_whitebox_template.py`, `generate-and-test.py`,
  `Dockerfile` — challenge source and build files. The build produces the
  handout: the whitebox `encryptor.py` and the encrypted intel
  `secret-message.txt`.
- `challenge.yml` — challenge metadata (author, flag, deployment config).
