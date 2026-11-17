---
title: Starcraft
event: Midnight Sun 2020 Quals
year: 2020
category: pwn
difficulty: unknown
tags: []
authors: [Calle Svensson]
source_repo: git@github.com:ZetaTwo/midnightsunctf-2020.git
source_path: qualifiers/zetatwo/starcraft
---

# Starcraft

We have identified that the sysadmin likes to spend his off time playing
this great classic. However, they should maybe not do it when logged in on
that computer.

## Context

Midnight Sun CTF 2020 Quals. Handout: `starcraft1-dist.tgz`. Exploits the
original StarCraft (1.16.1) client via a custom map / EUD trigger.

## Files

Original challenge source/handout files as committed to the organizer repo.
The handout `starcraft1-dist.tgz` is packaged by `build-dist.sh` via the
`Dockerfile` (CI builds it; not committed).
See `INSTRUCTIONS.md` for the original challenge-setup notes.
