#!/usr/bin/env python3
# CI solver: tricky.py runs itself as a zip (the `unused` bytes literal), whose
# __main__.py hooks input() to XOR the password with `snek` before comparing
# it to `target`. Extract the key from the embedded zip and undo the XOR.
import ast
import io
import itertools
import re
import zipfile

src = open("/handout/tricky.py").read()
target = bytes.fromhex(re.search(r'^target = "([0-9a-f]+)"', src, re.M).group(1))
zipdata = ast.literal_eval(re.search(r'^unused = (b".*")$', src, re.M).group(1))
main = zipfile.ZipFile(io.BytesIO(zipdata)).read("__main__.py").decode()
snek = ast.literal_eval(re.search(r'^snek = (b".*")$', main, re.M).group(1))
print(bytes(x ^ y for x, y in zip(target, itertools.cycle(snek))).decode())
