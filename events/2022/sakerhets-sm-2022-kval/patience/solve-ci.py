#!/usr/bin/env python3
# CI solver for Patience (GIF forensics). The flag is drawn across animation
# frames that flash by too fast to read; slowing the frame delays (see
# adjust-timings.py) reveals it. The frames themselves are deterministic, so we
# extract them and assert their pixel hash -- the flag is read off them visually.
import hashlib

from PIL import Image, ImageSequence

h = hashlib.sha256()
for frame in ImageSequence.Iterator(Image.open("/handout/patience.gif")):
    h.update(frame.convert("RGBA").tobytes())
print(h.hexdigest())
