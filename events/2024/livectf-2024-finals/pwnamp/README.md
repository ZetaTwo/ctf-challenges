---
title: Pwnamp
event: LiveCTF 2024 Finals
year: 2024
category: pwn
difficulty: unknown
tags: [heap, treesort, function-pointer]
authors: [Calle Svensson]
source_repo: https://github.com/Live-CTF/LiveCTF-DEFCON32
source_path: finals/challenges/pwnamp
---

# Pwnamp

Sometimes I really miss those nice old music players where you could
nicely organize your local collection of songs.

## Context

A tool for managing a local music collection: create/delete songs and
playlists, and sort playlists by artist, title, or release year. Sorting
happens on view via a treesort variant that builds an implicit tree
without allocating enough memory — an input that forces a very unbalanced
tree causes an out-of-bounds heap write. That write can overwrite the
sorting function pointer of an adjacent playlist with a win function,
which then gets called when that playlist is displayed.

Hint from the author: the library index of the song is what's written
into the tree, so you need a large number of songs whose titles are
prefixes of each other (the reference solution used
`XXXXXXXZXXZXXZY`/`XXXXXXXZXXZXXZX` as the last two titles) to force the
imbalance.

## Files

- `challenge/` — challenge source and build files.
- `solution/` — solve script.
