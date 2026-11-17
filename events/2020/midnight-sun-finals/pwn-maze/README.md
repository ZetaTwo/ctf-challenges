---
title: Pwn Maze
event: Midnight Sun 2020 Finals
year: 2020
category: pwn
difficulty: unknown
tags: []
authors: [Calle Svensson]
source_repo: git@github.com:ZetaTwo/midnightsunctf-2020.git
source_path: finals/zetatwo/pwn-maze
---

# Pwn Maze

AFTER WANDERING THE MATRIX FOR A LONG TIME YOU COME ACROSS THIS LONG
FORGOTTEN CORNER OF THE WORLD. YOU OPEN THE DOOR AND STEP INTO THE DARKNESS.
WILL YOU MAKE IT OUT ALIVE?

## Context

500 points at Midnight Sun CTF 2020 Finals. Handout: `maze.tgz`. Service:
`nc maze-01.play.midnightsunctf.se 10000`.

## Files

Original challenge source/handout files as committed to the organizer repo.
The binary and the handout `maze.tgz` (binary + libc) are built by
`docker/Dockerfile` (CI builds them; not committed).
