#!/usr/bin/env python3
# CI solver for NotObfuscated -- fully from the handout binary, no baked-in
# constants. The check computes res1 = (in+B)*A + C over an RNS ring (moduli
# {4,5,13} => Z/260), xors res1 with D, and compares to a target. The optimizer
# folds A and target into the code, so we recover the check dynamically:
#
#   * libdebug runs the binary and breaks just before the xor loop, where res1
#     (16 packed RNS values) and D sit on the stack (rsp+0xc0 / rsp+0xe0).
#   * res1 is affine in the 16 input bytes, so feeding 0 and each unit vector
#     reconstructs res1 = L*in + c over Z/260 in 17 runs.
#   * target is read from the 16 `and eax,0xfff; cmp ...` immediates in .text.
#
# Then res1 must equal rns_xor(target, D) (xor is involutive); the xor-then-mod
# step has two preimages for one element, so we solve L*in = R-c mod 260 for
# both and let the binary pick -- it only prints the flag for the real key.
import itertools
import os
import shutil
import struct
import subprocess
from math import gcd

from libdebug import debugger

MOD = 260
BP = 0x1BA0  # first xor-loop iteration; res1 @ rsp+0xc0, D @ rsp+0xe0

binary = shutil.copy("/handout/attachments/challenge", "/tmp/challenge")
os.chmod(binary, 0o755)

DEC = {((x % 4) << 8) | ((x % 5) << 4) | (x % 13): x for x in range(MOD)}


def dec(packed):
    return DEC[packed & 0xFFF]


def query(key):
    d = debugger(binary)
    pipe = d.run()
    d.breakpoint(BP, file="binary")
    d.cont()
    pipe.send(key.hex().encode())
    d.wait()
    rsp = d.regs.rsp
    r1 = d.memory[rsp + 0xC0, 32]
    dd = d.memory[rsp + 0xE0, 32]
    res1 = [dec(struct.unpack_from("<H", r1, 2 * i)[0]) for i in range(16)]
    D = [dec(struct.unpack_from("<H", dd, 2 * i)[0]) for i in range(16)]
    d.kill()
    d.terminate()
    return res1, D


# recover res1 = L*in + c  and  D
c, D = query(bytes(16))
L = [[0] * 16 for _ in range(16)]
for j in range(16):
    rj, _ = query(bytes(1 if k == j else 0 for k in range(16)))
    for out in range(16):
        L[out][j] = (rj[out] - c[out]) % MOD

# target: the 16 `and eax,0xfff` + cmp immediates, in order
data = open(binary, "rb").read()
packed, i = [], 0
needle = b"\x25\xff\x0f\x00\x00"
while (k := data.find(needle, i)) >= 0:
    i = k + 5
    p = data[i:i + 6]
    if p[0] == 0x3D:
        packed.append(struct.unpack_from("<I", p, 1)[0])
    elif p[:3] == b"\x66\x83\xf8":
        packed.append(p[3])
target = [dec(v) for v in packed[:16]]

# res1 must be a preimage of target under rns_xor(.,D)
cand = [[v for v in range(MOD) if ((v ^ D[i]) % MOD) == target[i]] for i in range(16)]


def solve(mat, b, m):
    n = len(mat)
    a = [row[:] + [b[r]] for r, row in enumerate(mat)]
    r = 0
    for col in range(n):
        piv = next((x for x in range(r, n) if gcd(a[x][col], m) == 1), None)
        if piv is None:
            return None
        a[r], a[piv] = a[piv], a[r]
        inv = pow(a[r][col], -1, m)
        a[r] = [(x * inv) % m for x in a[r]]
        for x in range(n):
            if x != r and a[x][col]:
                f = a[x][col]
                a[x] = [(a[x][t] - f * a[r][t]) % m for t in range(n + 1)]
        r += 1
    return [a[x][n] for x in range(n)]


for combo in itertools.product(*cand):
    sol = solve(L, [(combo[i] - c[i]) % MOD for i in range(16)], MOD)
    if sol and all(0 <= x <= 255 for x in sol):
        out = subprocess.run([binary], input=bytes(sol).hex().encode(), capture_output=True).stdout
        if b"ctf{" in out:
            print(out.decode(errors="replace"))
            break
