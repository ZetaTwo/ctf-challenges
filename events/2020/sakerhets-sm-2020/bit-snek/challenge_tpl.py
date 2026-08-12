#!/usr/bin/env python3

import zlib
import struct

haha = b'[PLACEHOLDER]'
oof = b'OOF{th3_p0ison_1t_stingzzzz}'

a = input('Hsssss, tell me why I should not kill you now: ').encode('ascii')
a += b'\x00'*(len(a)%2)
b = [0x13371337]
for c in [a[i:i+2] for i in range(0, len(a), 2)]:
    b.append(zlib.crc32(c, b[-1]))
b=b[1:]
b=struct.pack('<%dI' % len(b), *b)
b=bytes(x^y for x,y in zip(b, oof*len(b)))
if b==haha:
    print("Hssss. Yes, master")
else:
    print("HSSSS! Ahahahaha! Prepare to die!")
