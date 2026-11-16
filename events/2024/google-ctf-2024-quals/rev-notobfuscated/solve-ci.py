#!/usr/bin/env python3
# CI solver for NotObfuscated. The check computes res = (in+B)*A - C over an
# RNS ring (moduli {4,5,13} => arithmetic mod 260), xors with D and compares to
# a target; the binary's Matrix::operator- is bugged to *add*, so "-C" is "+C".
# A is invertible mod 260, but the xor-then-reduce-mod-260 step is not bijective
# (element 13 has two preimages), giving two candidate keys. We recover both,
# keep the one whose RC4 decryption is printable, feed that key to the handout
# binary, and let it print the flag. No key/flag constant is hardcoded.
import itertools
import shutil
import subprocess

MOD = 260
A = [208, 120, 107, 19, 138, 163, 11, 174, 217, 67, 60, 143, 13, 232, 181, 2]
B = [204, 147, 20, 132, 154, 26, 237, 176, 232, 87, 92, 120, 14, 199, 143, 127]
C = [255, 202, 133, 40, 117, 113, 70, 65, 109, 222, 152, 101, 151, 16, 101, 136]
# A^-1 mod 260 (given in the challenge source comment).
AINV = [167, 121, 11, 100, 137, 118, 93, 243, 137, 213, 179, 259, 134, 179, 241, 113]
D = [36, 77, 194, 181, 257, 33, 26, 1, 54, 11, 97, 7, 87, 50, 120, 182]
TARGET = [19, 40, 226, 64, 69, 4, 25, 235, 57, 208, 35, 51, 184, 47, 185, 223]


def sq(flat):
    return [flat[r * 4:r * 4 + 4] for r in range(4)]


def mmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(4)) % MOD for j in range(4)] for i in range(4)]


def msub(a, b):
    return [[(a[i][j] - b[i][j]) % MOD for j in range(4)] for i in range(4)]


def recover_key():
    a, ainv, b, c = sq(A), sq(AINV), sq(B), sq(C)
    cands = [[v for v in range(MOD) if ((v ^ D[i]) % MOD) == TARGET[i]] for i in range(16)]
    keys = []
    for combo in itertools.product(*cands):
        inb = mmul(msub(sq(list(combo)), c), ainv)  # (res1 - C) * A^-1 = in + B
        inm = msub(inb, b)
        key = bytes(inm[i // 4][i % 4] for i in range(16))
        if all(byte <= 255 for byte in key):
            keys.append(key)
    return keys


binary = shutil.copy("/handout/attachments/challenge", "/tmp/challenge")
subprocess.run(["chmod", "+x", binary], check=True)

for key in recover_key():
    out = subprocess.run([binary], input=key.hex().encode(), capture_output=True).stdout
    if b"ctf{" in out:
        print(out.decode(errors="replace"))
        break
