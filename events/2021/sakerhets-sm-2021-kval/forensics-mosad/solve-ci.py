#!/usr/bin/env python3
# CI solver for Mosad bild (image forensics). The handout mosad.png has its IHDR
# width/height zeroed ("size matters"); the flag is read off the image once the
# dimensions are restored. We recover them from the handout alone -- the real
# dimensions are the factorisation of the decompressed IDAT length whose every
# scanline filter byte is valid (<=4) and whose decoded image is vertically
# smooth (a real picture, not noise) -- decode, and assert the pixel hash, since
# the flag itself is visual.
import hashlib
import io
import struct
import zlib

from PIL import Image

png = open("/handout/mosad.png", "rb").read()
idat = b""
i = 8
while i < len(png):
    ln = struct.unpack(">I", png[i:i + 4])[0]
    if png[i + 4:i + 8] == b"IDAT":
        idat += png[i + 8:i + 8 + ln]
    i += 12 + ln
raw = zlib.decompress(idat)
n, ch = len(raw), 4

candidates = [
    (w, n // (1 + ch * w))
    for w in range(1, 5000)
    if n % (1 + ch * w) == 0 and all(raw[r * (1 + ch * w)] <= 4 for r in range(n // (1 + ch * w)))
]


def decode(w, h):
    data = bytearray(png)
    data[16:20] = struct.pack(">I", w)
    data[20:24] = struct.pack(">I", h)
    data[29:33] = struct.pack(">I", zlib.crc32(data[12:29]) & 0xFFFFFFFF)
    return Image.open(io.BytesIO(bytes(data))).convert("RGBA").tobytes()


def roughness(px, w):
    row = w * 4
    return sum(abs(px[i] - px[i - row]) for i in range(row, min(len(px), row * 50)))


w, h = min(candidates, key=lambda c: roughness(decode(*c), c[0]))
print(hashlib.sha256(decode(w, h)).hexdigest())
