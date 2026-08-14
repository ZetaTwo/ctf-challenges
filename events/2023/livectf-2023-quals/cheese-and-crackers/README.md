---
title: Cheese and Crackers
event: LiveCTF 2023 Quals
year: 2023
category: rev
difficulty: unknown
tags: [zig, obfuscation, dynamic-analysis, ncuts]
authors: [Calle Svensson]
source_repo: https://github.com/Live-CTF/LiveCTF-DEFCON31
source_path: qualifiers/challenges/cheese-and-crackers
---

# Cheese and Crackers

A new state-of-the-art obfuscation framework just dropped. Can you write
a tool to automatically defeat it?

## Context

An "n crackmes" style challenge: a simple character-by-character password
checker obfuscated via Zig compile-time code generation, which encrypts
the checker code and decrypts/calls it at runtime. Statically unwinding
the obfuscation is hard due to Zig's codegen, but dynamically it's
tractable — set a breakpoint on the `call [reg]` that invokes the
decrypted checker, extract and parse the instructions from memory, and
recover the password. Intended to be automated with a binary
instrumentation framework or GDB and solved against 20 samples in a row
to get the flag; instruction counting is called out as a viable
"cheese" shortcut.

## Files

- `challenge/` — challenge source and build files.
- `solution/`, `solution-josh/` — solve scripts.
