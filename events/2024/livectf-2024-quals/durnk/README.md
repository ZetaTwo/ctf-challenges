---
title: Durnk
event: LiveCTF 2024 Quals
year: 2024
category: pwn
difficulty: unknown
tags: [wine, winapi, rop, no-aslr]
authors: [Calle Svensson, Glenn Smith]
source_repo: https://github.com/Live-CTF/LiveCTF-DEFCON32
source_path: qualifiers/challenges/durnk
---

# Durnk

Had a couple too many glasses last night... Passed out in a haze
dreaming about something something "me maybe" challenges... I think I
hit my head on the windows?

## Context

Co-authored with Glenn Smith (`glenns`). Players get to call an
arbitrary WinAPI function of their choice, with one argument, as many
times as they want, running under Wine — which doesn't ASLR its module
addresses. The reference solution abuses `gets` itself as the primitive:
since the stack pointer address is known ahead of time, calling
`gets(stack_pointer)` lets the player overwrite the stack directly with a
ROP chain built from `msvcrt` gadgets. The commit notes call out that
`msvcrt`'s gadget selection for controlling `rdx` was unusually poor,
requiring a `pop rdx ; ror byte [rax-0x7d], 0xc4 ; retn` gadget instead
of anything cleaner.

## Files

- `challenge/` — challenge source and build files.
- `solution/` — solve script.
