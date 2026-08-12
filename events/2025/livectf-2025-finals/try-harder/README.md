---
title: Try Harder
event: LiveCTF 2025 Finals
year: 2025
category: rev
difficulty: unknown
tags: [control-flow, longjmp, vm]
authors: [Calle Svensson]
source_repo: https://github.com/Live-CTF/LiveCTF-DEFCON33
source_path: finals/challenges/try-harder
---

# Try Harder

Come check out the latest advancements in C code control flow.

## Context

The binary implements a simple stack-based VM whose dispatch loop control
flow runs through
[exceptions4c](https://github.com/guillermocalvo/exceptions4c), which is
built on `longjmp`. The program running inside the VM checks the flag one
character at a time, starting from the back — instruction counting is the
intended way to recover it.

## Files

- `challenge/` — challenge source and build files.
- `solution/`, `solution-zetatwo/` — solve scripts/notes.
