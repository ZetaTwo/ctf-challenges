---
title: "XYZ: Part 2"
event: Säkerhets-SM 2024 Final
year: 2024
category: rev
difficulty: unknown
tags: [incident-response, follow-up]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-problemskapning.git
source_path: 2024-final/reversing/xyz2
---

# XYZ: Part 2

Good job on finding that thing in the disk image. We have been locked
out of one of our other servers and we suspect they were compromised by
the same attacker. Can you try to regain access to it.

## Context

The follow-up to [XYZ: Part 1](../xyz1/README.md) — reuses the service
deployed for Part 1 (there's no separate service definition here), and is
solved using what was found in the Part 1 disk image. Has no challenge
files of its own beyond metadata.

## Files

- `challenge.yml` — challenge metadata (author, flag, deployment config).
