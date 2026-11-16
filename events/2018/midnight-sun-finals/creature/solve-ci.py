#!/usr/bin/env python3
# CI solver for creature. The handout is a Python core dump (the client crashed
# on a typo'd `ae.decrypt(m)` -> NameError). Its frame still holds the AES key
# and ciphertext the client had fetched, and -- crucially -- their hex forms
# (from requests' .text): one 64-hex-char key and one 96-hex-char ciphertext.
# Extract them and AES-256-ECB decrypt (PKCS#7) to revive the flag.
import re

from Crypto.Cipher import AES

core = open("/handout/creature", "rb").read()
key = bytes.fromhex(re.findall(rb"(?<![0-9a-f])[0-9a-f]{64}(?![0-9a-f])", core)[0].decode())
ct = bytes.fromhex(re.findall(rb"(?<![0-9a-f])[0-9a-f]{96}(?![0-9a-f])", core)[0].decode())

pt = AES.new(key, AES.MODE_ECB).decrypt(ct)
pt = pt[: -pt[-1]]  # strip PKCS#7 padding
print(pt.decode())
