#!/usr/bin/env python3.8

from snes9x_savestate import Snes9xSavestate
import gzip
import sys
from PIL import Image
import struct

state_filename = "dist/masterpiece.000"

with gzip.GzipFile(state_filename, 'rb') as fin:
    save_sate = Snes9xSavestate.from_io(fin)

image_data = None
for block in save_sate.blocks:
    if block.type == 'SHO':
        image_data = block.data
        break
if image_data is None:
    print("ERROR: Could not find SHO chunk. Savestate corrupted")
    sys.exit(-1)


image_width, image_height, is_interlaced, image_data = *struct.unpack('>HHB', image_data[:5]), image_data[5:]

im = Image.new('RGB', (image_width, image_height))
print(len(image_data), image_width, image_height, is_interlaced)

with open('test.dat', 'wb') as fout:
    fout.write(image_data)


pixel_data = [tuple(image_data[i:i+3]) for i in range(0, len(image_data), 3)]
#print(image_data)
im.putdata(pixel_data[:image_height*image_width])
im.show()
