#!/usr/bin/env python3
# solve.py's remote path with host/port from argv, reading the submitter's
# output before exiting (solve.py closes the connection right after sending).
import sys

from pwn import *

HOST = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"
PORT = int(sys.argv[2]) if len(sys.argv) > 2 else 8001

# Recovered with the gdbscript in solve.py.
guess = "xBase_F0xPro_HarB0ur_Cl1pp3r"

r = remote(HOST, PORT)
r.sendlineafter(b'password?', guess.encode())
r.sendlineafter(b'Correct', b'./submitter')
r.sendline(b'exit')
print(r.recvall(timeout=30).decode(errors='replace'))
