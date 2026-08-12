---
title: NotObfuscated
event: Google CTF 2024 Quals
year: 2024
category: rev
difficulty: unknown
tags: [crackme, llvm, optimization]
authors: [Calle Svensson]
source_repo: https://github.com/google/google-ctf
source_path: 2024/quals/rev-notobfuscated
---

# NotObfuscated

True story: I had planned on learning to write LLVM passes and use them
for obfuscation for this year's gCTF challenge. However, when I compiled
this code with optimizations enabled, I decided I didn't need to write an
obfuscator.

It's a crackme, you know the drill. GL HF!

Note: the challenge outputs the flag in the wrong format — instead of
`ctf{`, use `CTF{` when submitting.

## Context

A crackme whose "obfuscation" ended up being an accident of the compiler's
own optimizer rather than a purpose-built obfuscation pass, per the
author's own flavor text.

## Files

- `challenge/` — challenge source and build files (`src/`, `tool/`,
  `Makefile`).
- `attachments/` — files handed to contestants.
