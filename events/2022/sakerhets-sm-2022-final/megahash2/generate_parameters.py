#!/usr/bin/env python3
"""Random invertible HASH_LEN x HASH_LEN matrix over GF(2^8) and its inverse.

Pure-Python replacement for the original generate_parameters.sage (same JSON
output), so the build does not need SageMath. GF(2^8) uses Sage's default
modulus x^8 + x^4 + x^3 + x^2 + 1 (0x11d), which megahash.js reduces by.
"""

import json
import random
import sys

MOD = 0x11D


def mul(a, b):
    p = 0
    while a and b:
        if b & 1:
            p ^= a
        a <<= 1
        if a & 0x100:
            a ^= MOD
        b >>= 1
    return p


INV = [0] + [next(b for b in range(1, 256) if mul(a, b) == 1) for a in range(1, 256)]


def inverse(mat):
    """Gauss-Jordan inverse over GF(2^8), or None if singular."""
    n = len(mat)
    aug = [row[:] + [int(i == j) for j in range(n)] for i, row in enumerate(mat)]
    for col in range(n):
        pivot = next((r for r in range(col, n) if aug[r][col]), None)
        if pivot is None:
            return None
        aug[col], aug[pivot] = aug[pivot], aug[col]
        f = INV[aug[col][col]]
        aug[col] = [mul(f, x) for x in aug[col]]
        for r in range(n):
            if r != col and aug[r][col]:
                f = aug[r][col]
                aug[r] = [x ^ mul(f, y) for x, y in zip(aug[r], aug[col])]
    return [row[n:] for row in aug]


hash_len = int(sys.argv[1])
while True:
    matrix = [[random.randrange(256) for _ in range(hash_len)] for _ in range(hash_len)]
    matrix_inv = inverse(matrix)
    if matrix_inv is not None:
        break

print(json.dumps({"mod": MOD, "matrix": matrix, "matrix_inv": matrix_inv}))
