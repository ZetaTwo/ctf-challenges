---
title: Great Offers
event: Säkerhets-SM 2025 Kval
year: 2025
category: web
difficulty: unknown
tags: [sms, api-abuse]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-problemskapning.git
source_path: 2025-kval/web/great-offers
---

# Great Offers

I got some really annoying spam SMS the other day. It seems to be coming
from this service. Can you take a look and maybe get them to stop
sending me stuff?

## Context

A web challenge built around an SMS-sending service — a paired
`sms-client` container simulates the SMS side, while the main app
(`src/app.py`) is the vulnerable target contestants need to abuse to get
the flag (flag hint: "0rder_quickly_4nd_g3t_p0intz").

## Files

- `src/` — the main vulnerable web app (`app.py`, `Dockerfile` context).
- `sms-client/` — the SMS-client simulator (own app, DB, Makefile).
- `Dockerfile`, `sms-client.Dockerfile`, `compose-dev.yaml` —
  build/deployment files.
- `solve-zetatwo.py`, `solve-ntomsic.py` — solve scripts.
- `challenge.yml` — challenge metadata (author, flag, deployment config).
