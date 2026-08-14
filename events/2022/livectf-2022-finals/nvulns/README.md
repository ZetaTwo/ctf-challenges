---
title: nvulns
event: LiveCTF 2022 Finals
year: 2022
category: pwn
difficulty: unknown
tags: [menu, multi-vuln, uaf, format-string]
authors: [Calle Svensson]
source_repo: https://github.com/Live-CTF/LiveCTF-DEFCON30
source_path: challenges/nvulns
---

# nvulns

A "choose your vulnerability" menu binary offering 14 options, most of
them jokes (SQL injection, XSS, missing DMARC records, etc. that just
print a punchline) alongside a handful of real, exploitable primitives.

## Context

The metadata in the source repo was left as unfilled template text
(`challenge_id = "challenge_template"`), but this is a real, shipped
challenge — Dockerfile, config, and solve script are all present. The
genuine bugs behind the joke menu: a stack buffer overflow
(`vuln_stack_bof`, `fgets` into a 0x100 buffer with a 0x4000 size),
a format-string bug (`vuln_format_string`, `printf(input)`), and a
use-after-free (`vuln_malloc`/`vuln_free`/`vuln_use` on a heap-allocated
struct with a stale global pointer). An out-of-bounds array read/write
primitive is also present (`vuln_array_read`/`vuln_array_write`).

## Files

- `challenge/` — challenge source and build files.
- `solution/` — solve script.
