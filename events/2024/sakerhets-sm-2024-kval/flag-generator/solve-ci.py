#!/usr/bin/env python3
# CI solver: flag-generator XORs a flag-length byte array enc[] with the 8-byte
# little-endian key fib(param), where param is the largest Fibonacci index that
# fits in a u64 (fixed, flag-independent) -- running the binary itself is
# infeasible because it uses naive recursive fib(93). We derive the key and
# recover enc[] straight from the handout binary, then decrypt.
MASK = (1 << 64) - 1


def fib(n: int) -> int:
    # Fast doubling; same value (mod 2**64) as the binary's recursive fib.
    a, b = 0, 1
    for bit in bin(n)[2:]:
        c = (a * ((2 * b - a) & MASK)) & MASK
        d = (a * a + b * b) & MASK
        a, b = (d, (c + d) & MASK) if bit == "1" else (c, d)
    return a


# Largest fib index fitting in u64, mirroring encryptor.c's search.
param, best = 0, 0
i = 0
while True:
    r = fib(i)
    if r >= best:
        best, param, i = r, i, i + 1
    else:
        break

keyb = fib(param).to_bytes(8, "little")
data = open("/handout/flag-generator", "rb").read()

for off in range(len(data) - 4):
    dec = bytes(data[off + j] ^ keyb[j % 8] for j in range(min(64, len(data) - off)))
    if dec.startswith(b"SSM{") and b"}" in dec:
        print(dec[: dec.index(b"}") + 1].decode())
        break
