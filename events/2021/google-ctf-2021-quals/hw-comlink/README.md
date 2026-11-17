---
title: Comlink
event: Google CTF 2021 Quals
year: 2021
category: hardware
difficulty: unknown
tags: [z80, aes, firmware, emulator]
authors: [Calle Svensson]
source_repo: https://github.com/google/google-ctf
source_path: 2021/quals/hw-comlink
---

# Comlink

We have captured a spy. They were carrying this device with them. It
seems to be some kind of Z80-based processor connected to an antenna for
wireless communications. We also managed to record the last message they
sent but unfortunately it seems to be encrypted. According to our
research it seems like the device has an AES hardware peripheral for more
efficient encryption. You need to help us recover the message. We have
extracted the firmware running on the device and you can also program the
device with your own firmware to figure out how it works.

## Context

A hardware/reversing challenge built around a custom Z80 emulator with an
AES hardware peripheral bolted on. Competitors get the extracted firmware
(`firmware.ihx`) and a captured, encrypted transmission
(`captured_transmission.dat`), and can also flash their own firmware to
probe the AES peripheral's behavior — the intended bug lives in that
peripheral's implementation.

## Files

- `challenge/` — challenge source: the Z80+AES emulator, firmware, build
  files, server.
- `healthcheck/` — deployment healthcheck.
- `attachments/` — the handout README. The rest of the handout (the
  firmware `firmware.ihx` and `captured_transmission.dat`) is built by
  `challenge/Dockerfile` (CI builds it; not committed). The transmission
  rebuilds byte-identical to the original.
- `ORIGINAL_README.md` — Google's generic kCTF challenge-authoring
  template, shipped as-is in the original challenge directory.
