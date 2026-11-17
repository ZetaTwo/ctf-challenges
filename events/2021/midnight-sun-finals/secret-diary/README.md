---
title: secret-diary
event: Midnight Sun 2021 Finals
year: 2021
category: web
difficulty: unknown
tags: [web]
authors: [Calle Svensson]
source_repo: git@github.com:ZetaTwo/midnightsunctf-2021.git
source_path: finals/zetatwo/secret-diary
---

# secret-diary

This company is raising funds for their new secret diary service. Please
check it out so that our investors can decide whether to pour money on this
or the latest crypto scam.

## Context

500 points at Midnight Sun CTF 2021 Finals. Handout: `secretdiary.tgz`.
Service: `http://secretdiary-01.play.midnightsunctf.se:5000`.

## Files

Original challenge source/handout files as committed to the organizer repo.
The `Dockerfile` seeds `challenge.sqlite` with `dev/generate.py` and
packages the handout `dist/secretdiary.tgz` (`app.py`); neither is
committed.
