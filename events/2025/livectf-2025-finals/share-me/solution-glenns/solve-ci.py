#!/usr/bin/env python3
# CI solver. server.py accepts the flag iff its sha256 matches a hardcoded
# digest, then drops a shell. The flag is recovered offline by reversing the
# packed `crackme` binary (see carls_crypto_bs/); here we submit the recovered
# value and hand over to the shell so the manifest's stdin runs ./submitter.
import sys

from pwn import context, remote

context.log_level = "info"

HOST = sys.argv[1] if len(sys.argv) > 1 else "localhost"
PORT = int(sys.argv[2]) if len(sys.argv) > 2 else 31337

FLAG = b"LiveCTF{a_pr1m3_t00_far}"

r = remote(HOST, PORT)
r.sendlineafter(b"Flag:", FLAG)
r.interactive()
