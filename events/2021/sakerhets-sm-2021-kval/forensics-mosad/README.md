---
title: Mosad bild
event: Säkerhets-SM 2021 Kval
year: 2021
category: forensics
difficulty: unknown
tags: [image-forensics]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-2021.git
source_path: kval/forensics-mosad
---

# Mosad bild

Vi hittade den här bilden helt mosad på marken. Kan du hjälpa oss att
tyda den? ("We found this image totally mashed on the ground. Can you
help us decode it?")

## Context

An image-forensics challenge (the flag hint "s1ze_do3s_som3times_m4tter"
points at image dimensions/metadata mattering for recovery).

## Files

- `build.py` — build script that produces `mosad.png` from
  `original.png`.
- `mosad.png` — the file handed to contestants.
- `original.png` — the pre-mangled source image.
- `challenge.yml` — challenge metadata (author, flag, deployment config).
