---
title: No ROPlem
event: LiveCTF 2022 Finals
year: 2022
category: pwn
difficulty: unknown
tags: [rop, rc4, gadget-search]
authors: [Calle Svensson]
source_repo: https://github.com/Live-CTF/LiveCTF-DEFCON30
source_path: challenges/no-roplem
---

# No ROPlem

Sorry, I dropped all the code on the floor. You will have to put this
all together again.

## Context

The player supplies a 15-byte RC4 key, which is used to encrypt a 1 MB
buffer of zeroes; a `ret` instruction is then stamped in every 16 bytes
so the buffer is dense with usable gadgets. The (executable,
non-writable) buffer's address is handed to the player, who then submits
a 1 KB ROP chain built entirely out of gadgets scattered through that
effectively-random buffer. The intended approach is to reimplement the
keystream/gadget-placement generation offline, then search generated
buffers (across candidate keys) for a small set of gadgets sufficient to
build a working chain.

## Files

- `challenge/` — challenge source and build files.
- `solution/` — solve script.
