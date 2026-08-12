---
title: Something Rotten
event: LiveCTF 2024 Finals
year: 2024
category: misc
difficulty: unknown
tags: [pickle, deserialization, rc4]
authors: [Calle Svensson]
source_repo: https://github.com/Live-CTF/LiveCTF-DEFCON32
source_path: finals/challenges/something-rotten
---

# Something Rotten

I have encrypted my flag and now I want to decrypt it but it feels like
something is a bit sour.

## Context

A pickle file, when unpickled, runs a program that checks an input
password character by character — each character goes through an
arithmetic operation compared against a target, and the process exits on
the first mismatch, so only one password makes it all the way through.
That password then RC4-decrypts the flag, ultimately leading to a shell.
The intended approach is to reconstruct what determines whether `exit()`
is called and what feeds each check; the `fickle` tool is called out as
useful for making the pickle bytecode readable.

## Files

- `challenge/` — challenge source, handout, and build files.
- `solution-glenns/` — solve script/notes.
- `notes.txt` — author's own dev notes (kept as-is).
