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
(`c2/malware.py`, `c2/server.py`) that contestants analyze — the original
`.pcap` handout was distributed externally (Google Drive link in
`challenge.yml`), not committed to the repo.

For CI the capture is rebuilt offline by `generate/`: it reuses the real
HTTP malware download and RC4 C2 protocol and adds synthetic DNS/HTTPS
browsing noise, avoiding the original Chrome/compose setup and external
internet. The solve path (reverse the downloaded malware, decrypt the C2
channel) is unchanged.

## Files

- `victim/`, `c2/`, `dumper/` — the original containers used to generate
  the traffic capture (Dockerfiles, malware/C2 source).
- `docker-compose.yml`, `Makefile` — original build/deployment files.
- `generate/` — offline handout generator used by CI (crafts an
  equivalent `capture.pcap`).
- `solve-ci.py` — CI solver: reads `/handout/capture.pcap`, finds the C2
  stream, derives the RC4 key and decrypts the flag.
- `solve-ntomsic.py` — a tester's solve script (tied to the original pcap).
- `challenge.yml` — challenge metadata (author, flag, deployment config,
  external handout link).
