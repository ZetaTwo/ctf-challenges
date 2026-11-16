#!/usr/bin/env python3
# CI solver for Bit Snek. The challenge hashes the input two bytes at a time
# through a chained crc32 (seeded 0x13371337), packs the 32-bit results, and
# xors them with a fixed key, comparing against an embedded `haha`. We undo the
# xor to recover the hash chain, then invert each crc32 link by brute-forcing
# its 2-byte input (16-bit space), rebuilding the flag. No flag is hardcoded;
# `haha` comes from the built handout.
import re
import struct
import zlib

OOF = b"OOF{th3_p0ison_1t_stingzzzz}"
src = open("/handout/challenge.py").read()
haha = eval(re.search(r"haha = (b'[^']*')", src).group(1))

packed = bytes(a ^ b for a, b in zip(haha, OOF * len(haha)))
hashes = struct.unpack("<%dI" % (len(packed) // 4), packed)

flag = b""
prev = 0x13371337
for h in hashes:
    for cand in range(0x10000):
        pair = struct.pack("<H", cand)
        if zlib.crc32(pair, prev) == h:
            flag += pair
            prev = h
            break
    else:
        raise SystemExit("no crc32 preimage found")

print(flag.rstrip(b"\x00").decode())
