---
title: Loopy Brain
event: LiveCTF 2022 Finals
year: 2022
category: pwn
difficulty: unknown
tags: [brainfuck, esolang, rop]
authors: [Calle Svensson]
source_repo: https://github.com/Live-CTF/LiveCTF-DEFCON30
source_path: challenges/loopy-brain
---

# Loopy Brain

Everyone loves esolangs, right? Well me too, so I went back and
implemented an interpreter for the most classic one. I'm a little bit
short on memory though so you will have to work with what we have.

## Context

A Brainfuck interpreter with the data array placed directly after the
program array in memory, plus a bug: an unmatched `[` lets the
instruction pointer run off the end of the program buffer into the data
buffer. Players are limited to a 9-character program, so the intended
path is to write a tiny stager that uses the bug to jump into (and keep
writing/executing from) the data buffer, effectively bootstrapping a
much larger BF program at runtime. From there, arbitrary stack read/write
is reachable to leak the stack cookie and base address and build a ROP
chain.

## Files

- `challenge/` — challenge source and build files.
- `solution/` — solve script.
