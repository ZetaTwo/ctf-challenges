---
title: Whitecube
event: Google CTF 2022 Quals
year: 2022
category: rev
difficulty: unknown
tags: [gpu, shaders, white-box-crypto]
authors: [Calle Svensson]
source_repo: https://github.com/google/google-ctf
source_path: 2022/quals/rev-whitecube
---

# Whitecube

Enjoy our high-performance GPU-accelerated encryption solution. You can
try this free demo for a limited time to see how great our product is.

## Context

A reversing challenge presented as a GPU-accelerated ("high-performance")
encryption product — the actual encryption logic lives in GPU shaders
rather than regular CPU code, effectively acting as white-box crypto that
has to be reverse engineered out of the shader programs to decrypt the
provided `flag.enc`.

## Files

- `src/` — challenge source (`whitecube.cpp`, shaders, CMake build files).
- `attachments/` — files handed to contestants (`Whitecube.exe`,
  `flag.enc`).
