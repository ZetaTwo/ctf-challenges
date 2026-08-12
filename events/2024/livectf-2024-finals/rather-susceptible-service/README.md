---
title: Rather Susceptible Service
event: LiveCTF 2024 Finals
year: 2024
category: web
difficulty: unknown
tags: [ssrf, requests, adapter]
authors: [Calle Svensson]
source_repo: https://github.com/Live-CTF/LiveCTF-DEFCON32
source_path: finals/challenges/rather-susceptible-service
---

# Rather Susceptible Service

I'm still a bit sad that Google Reader shut down so I created my own feed
manager. Please take a look!

## Context

A feed-manager web app built on Python `requests`, which calls an internal
backend through an adapter that automatically attaches an API key to any
request whose URL matches a given prefix. The prefix match can be tricked
with a URL like `http://localhost:31337@attacker.com`, leaking the API key
to an attacker-controlled host. With the leaked key, the backend can be
contacted directly, eventually reaching a debug interface that grants code
execution.

## Files

- `challenge/` — challenge source (Flask app, templates), `Dockerfile`.
- `solution-josh/` — solve script/notes.
