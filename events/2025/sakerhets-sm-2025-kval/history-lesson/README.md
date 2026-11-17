---
title: History Lesson
event: Säkerhets-SM 2025 Kval
year: 2025
category: pwn
difficulty: unknown
tags: [kernel, linux, patch-review]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-problemskapning.git
source_path: 2025-kval/pwn/history-lesson
---

# History Lesson

We just received a new contribution to the Linux kernel from this new
maintainer which adds some extra error checking. Can you please review
their patch to check that it is working correctly?

## Context

A Linux kernel pwn challenge: a deliberately buggy patch
(`src/01-wait4.patch`) is applied to the kernel, and contestants exploit
the introduced bug via a custom-built kernel/initramfs deployed over TCP.
Per the author's own note in `challenge.yml`, this challenge borrows
heavily from `challenge-09` in the author's own
[ZetaTwo/potluckctf](https://github.com/ZetaTwo/potluckctf) repo and is
covered by that repo's Apache 2.0 license (see `LICENSE`).

## Files

- `src/`, `kernel.Dockerfile`, `Dockerfile`, `Makefile` — kernel patch,
  build config, and build files (as shipped; the two Dockerfiles are part
  of the handout).
- `ci.Dockerfile` — CI build: the kernel and initramfs archives (`build/`
  in the Makefile flow), the handout `historylesson.zip`, and the served
  image. None of these outputs are committed.
- `dist/` — packaging Makefile for the handout.
- `solve-zetatwo/`, `solve-ntomsic.py` — solve scripts.
- `LICENSE` — Apache 2.0 license (inherited from the borrowed potluckctf
  challenge).
- `challenge.yml` — challenge metadata (author, flag, deployment config).
