#!/usr/bin/env python3
# CI solver for diary (git forensics). The handout is a torn git repo; the flag
# lives in an unreferenced ("dangling") object -- "if an object ref falls and no
# one hears". We zlib-inflate every loose object under the handout and search
# for the flag, so reachability (and having git installed) does not matter.
import os
import re
import zlib

HANDOUT = "/handout"
pat = re.compile(rb"midnight\{[^}]*\}")

for base, _, files in os.walk(HANDOUT):
    if os.sep + ".git" + os.sep + "objects" not in base + os.sep:
        continue
    if "pack" in base:
        continue
    for name in files:
        try:
            data = zlib.decompress(open(os.path.join(base, name), "rb").read())
        except (OSError, zlib.error):
            continue
        m = pat.search(data)
        if m:
            print(m.group().decode())
            raise SystemExit
