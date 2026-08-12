#!/usr/bin/env python3

import zlib
import struct

FLAG = 'SSM{b1tt3n_By_an_itty_b1tty_bit_sn3k}'
XOR_KEY = b'OOF{th3_p0ison_1t_stingzzzz}'

def hash_data(data):
    data += b'\x00'*(len(data)%2)
    res = [0x13371337]
    for pair in [data[i:i+2] for i in range(0, len(data), 2)]:
        res.append(zlib.crc32(pair, res[-1]))
    return res[1:]

flag_hash = hash_data(FLAG.encode('ascii'))
flag_packed = struct.pack('<%dI' % len(flag_hash), *flag_hash)
flag_encrypted = bytes(x^y for x,y in zip(flag_packed, XOR_KEY*len(flag_packed)))
print(flag_encrypted.hex())

with open('challenge_tpl.py', 'r') as fin:
    challenge_template = fin.read()
challenge_template = challenge_template.replace('[PLACEHOLDER]', ''.join('\\x%02x' % x for x in flag_encrypted))
with open('challenge.py', 'w') as fout:
    fout.write(challenge_template)
