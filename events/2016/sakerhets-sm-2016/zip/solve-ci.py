#!/usr/bin/env python3
# CI solver: the handout image is a PNG/ZIP polyglot (ZIP central directory is
# read from the end of the file, so appending it after the PNG still extracts).
# Read flag.txt out of the embedded archive.
import zipfile

with zipfile.ZipFile("/handout/static/mora.png") as z:
    print(z.read("flag.txt").decode())
