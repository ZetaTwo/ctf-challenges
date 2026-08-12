---
title: Patience
event: Säkerhets-SM 2022 Kval
year: 2022
category: forensics
difficulty: easy
tags: [gif, animation, image-forensics]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-2022.git
source_path: kval/forensics/patience
---

# Patience

Vi var helt säkra på att vi skulle hitta en flagga på platsen så vi
skyndade dit men det enda vi fann var den här bilden. ("We were
completely sure we'd find a flag at the location so we rushed there, but
the only thing we found was this image.")

## Context

An easy forensics challenge built around an animated GIF
(`patience.gif`) whose individual frames (see `frames/`) need to be
extracted/examined to find the flag — the flag hint
("glory-fav0urs-th3-patient") points at needing to slow down and look
frame by frame (`adjust-timings.py` adjusts frame delays).

## Files

- `patience.gif` — the file handed to contestants.
- `frames/` — the individual source frames.
- `adjust-timings.py`, `Makefile` — build script for assembling the GIF.
- `challenge.yml` — challenge metadata (author, flag, deployment config).
