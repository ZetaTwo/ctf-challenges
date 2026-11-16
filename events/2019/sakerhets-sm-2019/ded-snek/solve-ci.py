#!/usr/bin/env python3
# Recovers the flag from ded-snek's embedded constants. The challenge computes
#   sn3k = (d4ng3r XOR flag) XOR (ded * 100)
# where ded = sha256^3(n00dle); inverting the XORs gives the flag back.
import hashlib

n00dle = b"XSYhkSjdMmuAdudrQDmT"
d4ng3r = [219, 229, 52, 29, 24, 115, 190, 99, 147, 44, 243, 207, 184, 83, 9,
          153, 21, 37, 89, 141, 87, 138, 67, 180, 166, 37, 18]
sn3k = bytes.fromhex("95844d7ce5c13e16ffa9958e0d19d6dff5058b563ac5dc7805953b")

ded = hashlib.sha256(hashlib.sha256(hashlib.sha256(n00dle).digest()).digest()).digest()
keystream = ded * 100

flag = bytes(s ^ d ^ k for s, d, k in zip(sn3k, d4ng3r, keystream))
print(flag.decode())
