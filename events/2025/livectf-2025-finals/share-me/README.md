---
title: Share Me
event: LiveCTF 2025 Finals
year: 2025
category: rev
difficulty: unknown
tags: [malware, sha256, rc4, packed]
authors: [Calle Svensson]
source_repo: https://github.com/Live-CTF/LiveCTF-DEFCON33
source_path: finals/challenges/share-me
---

# Share Me

One of our workstations got hit by some malware. Here is the sample we
managed to recover.

## Context

A packed, targeted binary that derives a key from the first 5 characters
of the victim's username, hashed with a SHA-256 variant whose constants
are tweaked and computed at runtime (to make static analysis harder). With
the right username, the derived key RC4-decrypts an inner payload that's a
simple flag checker. The 5-byte username prefix is meant to be
brute-forced; the author's hint flags the modified SHA-256 constants as
the thing to double-check.

## Files

- `challenge/` — challenge source and build files.
- `solution-glenns/` — the offline reversing tool (`carls_crypto_bs/`, a
  Rust brute-forcer with a vendored RustCrypto `sha2` crate for the modified
  hash) and `solve-ci.py`, the CI solver that submits the recovered flag and
  runs `./submitter` in the shell the server drops.
