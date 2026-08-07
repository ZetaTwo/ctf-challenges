#!/usr/bin/env python3

from snes9x_savestate import Snes9xSavestate

state_filename = "MarioPaint.002.dat"

save_sate = Snes9xSavestate.from_file(state_filename)

print(save_sate.version)
for block in save_sate.blocks:
    print(block.type)
    with open('parsed/%s.%s.dat' % (state_filename, block.type.lower()), 'wb') as fout:
        fout.write(block.data)
