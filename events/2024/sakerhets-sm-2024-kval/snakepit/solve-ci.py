#!/usr/bin/env python3
# CI solver: peel the layers of /handout/challenge.py. Each layer's dig()
# compares one flag character and decodes the next layer as
# xor(zlib(base64(thing)), key); the innermost layer decodes to nothing.
import base64
import re
import zlib

layer = open("/handout/challenge.py").read()
flag = ""
while True:
    thing = re.search(r"thing = '([^']*)'", layer).group(1)
    flag += re.search(r"code\[0\] == '(.)'", layer).group(1)
    key = int(re.search(r"bytes\(x\^(0x[0-9a-f]+) for", layer).group(1), 16)
    layer = bytes(x ^ key for x in zlib.decompress(base64.b64decode(thing))).decode()
    if not layer:
        break
print(flag)
