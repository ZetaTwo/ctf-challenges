#!/usr/bin/env python3
# CI solver for "The Big Bad Tables" (white-box AES). The encryptor is a
# table-based AES: each of the 16 state positions per round has its own 256->256
# lookup that folds in AddRoundKey+SubBytes, followed by ShiftRows and
# MixColumns; messages are CBC (IV is the first ciphertext block). Every table
# is a bijection, so we invert the whole encrypt() -- invert each table,
# ShiftRows and MixColumns -- and run it in CBC decrypt. No key is recovered;
# the tables themselves are the handout.
import importlib.util

spec = importlib.util.spec_from_file_location("whitebox", "/handout/encryptor.py")
wb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(wb)  # __main__ guard means importing does no I/O
TABLES = wb.Encryptor.tables


def gmul(a, b):
    p = 0
    for _ in range(8):
        if b & 1:
            p ^= a
        hi = a & 0x80
        a = (a << 1) & 0xFF
        if hi:
            a ^= 0x1B
        b >>= 1
    return p


INV_TABLES = [[[0] * 256 for _ in range(16)] for _ in range(11)]
for r in range(11):
    for pos in range(16):
        for x in range(256):
            INV_TABLES[r][pos][TABLES[r][pos][x]] = x


def inv_apply(s, itab):
    for i in range(4):
        for j in range(4):
            s[i][j] = itab[i * 4 + j][s[i][j]]


def inv_shift_rows(s):
    s[1][1], s[2][1], s[3][1], s[0][1] = s[0][1], s[1][1], s[2][1], s[3][1]
    s[2][2], s[3][2], s[0][2], s[1][2] = s[0][2], s[1][2], s[2][2], s[3][2]
    s[3][3], s[0][3], s[1][3], s[2][3] = s[0][3], s[1][3], s[2][3], s[3][3]


def inv_mix(s):
    for i in range(4):
        a = s[i]
        s[i] = [
            gmul(a[0], 14) ^ gmul(a[1], 11) ^ gmul(a[2], 13) ^ gmul(a[3], 9),
            gmul(a[0], 9) ^ gmul(a[1], 14) ^ gmul(a[2], 11) ^ gmul(a[3], 13),
            gmul(a[0], 13) ^ gmul(a[1], 9) ^ gmul(a[2], 14) ^ gmul(a[3], 11),
            gmul(a[0], 11) ^ gmul(a[1], 13) ^ gmul(a[2], 9) ^ gmul(a[3], 14),
        ]


def decrypt_block(ct):
    s = [[ct[4 * i + j] for j in range(4)] for i in range(4)]
    inv_apply(s, INV_TABLES[10])
    inv_shift_rows(s)
    inv_apply(s, INV_TABLES[9])
    for r in range(8, -1, -1):
        inv_mix(s)
        inv_shift_rows(s)
        inv_apply(s, INV_TABLES[r])
    return bytes(s[i][j] for i in range(4) for j in range(4))


data = bytes.fromhex(open("/handout/secret-message.txt").read().strip())
prev, out = data[:16], b""
for i in range(16, len(data), 16):
    block = data[i:i + 16]
    out += bytes(x ^ y for x, y in zip(decrypt_block(block), prev))
    prev = block

out = out[:-out[-1]]  # strip PKCS#7 padding
print(out.decode(errors="replace"))
