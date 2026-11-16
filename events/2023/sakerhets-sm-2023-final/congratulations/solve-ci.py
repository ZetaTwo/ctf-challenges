#!/usr/bin/env python3
# CI solver for congratulations/condolences. The validate() function is
# XOR-obfuscated at build (key 0x13, incrementing) and base64'd into
# `let validate = "..."`. Fetch the served JS, reverse that, and read the
# accepted inner string -> SSM{inner}.
import base64
import re
import sys

import requests

TARGET = sys.argv[1] if len(sys.argv) > 1 else "http://localhost"
js = requests.get(TARGET.rstrip("/") + "/congratulations.js", timeout=30).text

data = base64.b64decode(re.search(r'let validate\s*=\s*"([^"]+)"', js).group(1))
key = 0x13
src = ""
for c in data:
    src += chr(c ^ key)
    key = (key + 1) & 0xFF

inner = re.search(r'inner\s*!=\s*"([^"]+)"', src).group(1)
print("SSM{" + inner + "}")
