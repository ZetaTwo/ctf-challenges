#!/usr/bin/env python3

import gzip

base_name = 'MarioPaint.001.dat'
chunk_names = [ 'NAM', 'CPU', 'REG', 'PPU', 'DMA', 'VRA', 'RAM', 'SRA', 'FIL', 'SND', 'CTL', 'TIM', 'SHO' ]

savestate_data = b''
savestate_data += b'#!s9xsnp:0011\n'

for chunk_name in chunk_names:
    savestate_data += chunk_name.encode('ascii')
    with open('pieces/%s.%s.dat' % (base_name, chunk_name.lower()), 'rb') as fin:
        chunk_data = fin.read()
        savestate_data += (':%06d:' % len(chunk_data)).encode('ascii')
        savestate_data += chunk_data

with open('built-savestate.000', 'wb') as fout:
    fout.write(gzip.compress(savestate_data, mtime=0))
