#!/usr/bin/env python3
# CI solver for lottery (client-side JS reversing). Fetch lottery.js from the
# deployed site and recover the winning ticket from validate()'s XOR check
# (ticket = target XOR key), then RC4-decrypt ENCRYPTED_FLAG with it.
import base64
import re
import sys

import requests

TARGET = sys.argv[1] if len(sys.argv) > 1 else "http://localhost"
js = requests.get(TARGET.rstrip("/") + "/lottery.js", timeout=30).text

enc = base64.b64decode(re.search(r'ENCRYPTED_FLAG\s*=\s*"([^"]+)"', js).group(1))
key = [int(x) for x in re.search(r'const key\s*=\s*\[([0-9,\s]+)\]', js).group(1).split(",") if x.strip()]
target = re.search(r'!==\s*"([A-Z0-9]+)"', js).group(1)
ticket = "".join(chr(ord(target[i]) ^ key[i]) for i in range(len(target)))


def rc4(k, data):
    k = [ord(c) for c in k]
    s = list(range(256))
    j = 0
    for i in range(256):
        j = (j + s[i] + k[i % len(k)]) % 256
        s[i], s[j] = s[j], s[i]
    i = j = 0
    out = bytearray()
    for b in data:
        i = (i + 1) % 256
        j = (j + s[i]) % 256
        s[i], s[j] = s[j], s[i]
        out.append(b ^ s[(s[i] + s[j]) % 256])
    return bytes(out)


print(rc4(ticket, enc).decode(errors="replace"))
