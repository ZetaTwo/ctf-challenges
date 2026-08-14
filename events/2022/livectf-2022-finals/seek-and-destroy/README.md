---
title: Seek and Destroy
event: LiveCTF 2022 Finals
year: 2022
category: pwn
difficulty: unknown
tags: [proc, file-io, rop]
authors: [Calle Svensson]
source_repo: https://github.com/Live-CTF/LiveCTF-DEFCON30
source_path: challenges/seek-and-destroy
---

# Seek and Destroy

Search, seek, and destroy those file handles! Now that's what I call a
metal solution.

## Context

A basic open/read/seek file menu with no path restrictions, so players
can open `/proc/self/*`. Reading `/proc/self/maps` reveals where the
binary and its libraries are loaded, and writing to `/proc/self/mem`
then gives arbitrary code execution — write shellcode (or a ROP chain)
directly into the process's own memory via the file API.

## Files

- `challenge/` — challenge source and build files.
- `solution/` — solve script.
