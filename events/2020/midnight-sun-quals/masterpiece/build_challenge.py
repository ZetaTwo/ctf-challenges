#!/usr/bin/env python3.8

from snes9x_savestate import Snes9xSavestate
import gzip

state_filename = "MarioPaint.001"

with gzip.GzipFile('src/%s' % state_filename, 'rb') as fin:
    save_sate = Snes9xSavestate.from_io(fin)

savestate_data = b''
savestate_data += b'#!s9xsnp:0011\n'

for block in save_sate.blocks:
    savestate_data += block.type.encode('ascii')
    savestate_data += (':%06d:' % block.length.value).encode('ascii')
    if block.type != 'CPU':
        savestate_data += block.data
    else:
        savestate_data += b'\x00'*block.length.value


with open('dist/masterpiece.000', 'wb') as fout:
    fout.write(gzip.compress(savestate_data, mtime=0))
