---
title: Lost on the Ocean
event: LiveCTF 2024 Finals
year: 2024
category: rev
difficulty: unknown
tags: [crackme, harbour, xbase]
authors: [Calle Svensson]
source_repo: https://github.com/Live-CTF/LiveCTF-DEFCON32
source_path: finals/challenges/lost-on-the-ocean
---

# Lost on the Ocean

I have been lost on the ocean for quite a while now. This person claims to
be able to lead me to shore if I can just provide the correct password.

## Context

A basic crackme implemented in Harbour, an open-source implementation of
Clipper (itself based on dBase and the rest of the xBase family). The
crackme checks the password character by character and exits on the first
mismatch, so the most straightforward solve is instruction counting — the
reference solution uses a GDB script with a breakpoint in `hb_itemStrCmp`
to recover the character being compared at each step.

## Files

- `challenge/` — challenge source and build files.
- `solution-josh/` — solve script/notes.
