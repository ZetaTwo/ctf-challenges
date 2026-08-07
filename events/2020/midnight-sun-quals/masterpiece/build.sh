#!/bin/sh

ksc -no-version-check -t python snes9x_savestate.ksy
mkdir -p dist
python3.8 build_challenge.py
tar czvf masterpiece-dist.tgz dist
