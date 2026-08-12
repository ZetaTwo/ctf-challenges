#!/usr/bin/env python

import random
import hashlib
import string

FLAG = "SSM{d4ng3r_n00dle_iz_ALIVE}"

def xor(a, b):
    return ''.join([chr(ord(x[0])^ord(x[1])) for x in zip(a,b)])

n00dle = ''.join([random.choice(string.ascii_letters) for _ in range(20)])
d4ng3r = [random.randint(0, 255) for _ in range(len(FLAG))]
ded = hashlib.sha256(hashlib.sha256(hashlib.sha256(n00dle).digest()).digest()).digest()
sn3k = xor(xor([chr(x) for x in d4ng3r], FLAG), ded*100).encode('hex')

print("n00dle = '%s'" % n00dle)
print("d4ng3r = %s" % repr(d4ng3r))
print("sn3k = '%s'" % sn3k)
