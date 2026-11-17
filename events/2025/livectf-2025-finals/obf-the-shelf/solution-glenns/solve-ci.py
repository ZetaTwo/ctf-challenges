#!/usr/bin/env python3
# CI solver. The server runs `wine challenge.exe && /bin/sh`, so entering the
# flag the (obfus.h-obfuscated) checker accepts drops a shell. check()'s
# per-character tests are each an invertible VM_ADD/SUB/MUL over a byte, so
# the flag is recovered straight from the generated check.c (glenns reached
# the same string dynamically, by timing wine runs of patched copies). We
# submit it and hand over so the manifest's stdin runs ./submitter.
import sys

from pwn import context, remote

context.log_level = "info"

HOST = sys.argv[1] if len(sys.argv) > 1 else "localhost"
PORT = int(sys.argv[2]) if len(sys.argv) > 2 else 31337

FLAG = b"LiveCTF{obfus.h_is_pretty_cool}"

# challenge.exe's own stdout (the prompt and "Correct!") does not reach us
# through wine, but on success server.sh runs `&& /bin/sh`, so we just send
# the flag and hand over: the manifest's stdin (./submitter) is read by that
# shell once wine exits (~20s). The FLAG token is consumed by the exe's
# scanf; the rest stays buffered for the shell.
r = remote(HOST, PORT)
r.sendlineafter(b"flag:", FLAG)
r.interactive()
