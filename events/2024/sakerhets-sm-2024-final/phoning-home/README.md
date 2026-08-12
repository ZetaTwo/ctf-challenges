---
title: Phoning Home
event: Säkerhets-SM 2024 Final
year: 2024
category: forensics
difficulty: unknown
tags: [malware, c2, network-forensics, pcap]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-problemskapning.git
source_path: 2024-final/forensics/phoning-home
---

# Phoning Home

We have successfully digitalized lake Sognsvann, at last! But now there
is some worrying traffic emerging... People are swarming to the lake and
we suspect some bad actors have infected the lake admin laptop.

## Context

A network-forensics challenge built around a simulated malware
infection: a `victim`/`c2`/`dumper` set of containers (see
`docker-compose.yml`) generate a malware C2 traffic capture
(`c2/malware.py`, `c2/server.py`) that contestants analyze — the actual
`.pcap` handout is distributed externally (Google Drive link in
`challenge.yml`), not committed to the repo.

## Files

- `victim/`, `c2/`, `dumper/` — the containers used to generate the
  traffic capture (Dockerfiles, malware/C2 source).
- `docker-compose.yml`, `Makefile` — build/deployment files.
- `solve-ntomsic.py` — a tester's solve script.
- `challenge.yml` — challenge metadata (author, flag, deployment config,
  external handout link).
