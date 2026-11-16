#!/usr/bin/env python3
# CI solver: the server (src/server.py) checks sha256 of the flag and drops a
# shell when correct. The flag is recovered in solve.py by reversing the
# challenge binary's max-subarray computation. Submit it, then hand over to
# interactive() so the manifest's stdin ("./submitter") runs in the shell.
import sys

from pwn import context, remote

context.log_level = "info"

HOST = sys.argv[1] if len(sys.argv) > 1 else "localhost"
PORT = int(sys.argv[2]) if len(sys.argv) > 2 else 31337

FLAG = b"LiveCTF{bl4zing_f4st_0h_y3ah}"

r = remote(HOST, PORT)
r.sendlineafter(b"Flag:", FLAG)
r.interactive()
