---
title: Copy Protection Challenge
event: Säkerhets-SM 2020
year: 2020
category: rev
difficulty: unknown
tags: [nacl, code-signing, jail]
authors: [Calle Svensson]
source_repo: git@github.com:Kodsport/sakerhetssm-2020.git
source_path: reversing-copy-protection
---

# Reversing: Copy Protection Challenge

A reversing challenge built around a NaCl (`libsodium`)-based code
signing / license-checking scheme (`src/sign_binary.py`,
`src/check_license.py`), served through an `nsjail`-sandboxed service
(`server/server.py`).

## Files

- `src/` — challenge source (`challenge.c`, license
  check/signing scripts).
- `server/` — the deployed service (`server.py`, jail run scripts).
- `solution/generate-patch.py` — author's own solve/patch script.
- `Dockerfile`, `build.sh`, `build-local.sh`, `run.sh` — build/deployment
  files.
- `package/` — packaged handout for contestants (includes its own
  `README.md`).
- `ORIGINAL_README.md` — author's original setup notes (NaCl docs link,
  build/run instructions), preserved as-is.
