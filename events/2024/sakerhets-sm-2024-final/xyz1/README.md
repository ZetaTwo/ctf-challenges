---
title: "XYZ: Part 1"
event: Säkerhets-SM 2024 Final
year: 2024
category: forensics
difficulty: unknown
tags: [disk-forensics, incident-response, sshd-backdoor]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-problemskapning.git
source_path: 2024-final/reversing/xyz1
---

# XYZ: Part 1

Several of our servers have been acting a bit strangely recently. We
suspect something bad has happened to it. We managed to create a disk
image of one of them. Can you take a look and see if you can find
anything suspicious.

Note: the deployed service is only relevant for "XYZ: Part 2".

## Context

An incident-response/forensics challenge — contestants get a disk image
of a compromised server (distributed externally via Google Drive, not
committed to the repo) and need to find an `sshd` backdoor
(`sshd-crypto-hook.c`, `sshd-init-hook.c`). Sets up
[XYZ: Part 2](../xyz2/README.md), which reuses the same deployed
service to actually exploit the compromised access found here.

## Files

- `challenge/` — the backdoor/hook source used to build the compromised
  image (`sshd-crypto-hook.c`, `sshd-init-hook.c`, injector/test files,
  `Dockerfile`).
- `build-vms.hcl`, `dev-notes.txt` — Packer-based VM image build files.
- `http-server/preseed.cfg` — Debian preseed config used during image
  build.
- `solve-zetatwo/` — author's own solve script.
- `challenge.yml` — challenge metadata (author, flag, deployment config).
  Note: the disk image handout itself is not in this repo (external link
  only) — the author's own comment in `challenge.yml` warns not to
  rebuild it, as doing so would leak the flag.
