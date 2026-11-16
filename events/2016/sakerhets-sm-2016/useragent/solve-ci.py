#!/usr/bin/env python3
# CI solver for useragent: the "red team" base is gated on a User-Agent that
# contains "red" (or "röd").
import re
import sys

import requests

TARGET = sys.argv[1] if len(sys.argv) > 1 else "http://localhost"
r = requests.get(TARGET.rstrip("/") + "/", headers={"User-Agent": "red-team-vehicle"}, timeout=30)
m = re.search(r"Flaggan är ([^\s\".<]+)", r.text)
if m:
    print(m.group(1))
