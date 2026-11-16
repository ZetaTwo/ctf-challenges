#!/usr/bin/env python3
# CI solver: solve.py's side channel (count executed translation blocks under
# qemu-user), run against the handout binary, then submit the recovered flag
# and run the LiveCTF submitter in the shell server.sh drops us into.
import asyncio
import os
import string
import subprocess
import sys

from pwn import remote

HOST = sys.argv[1] if len(sys.argv) > 1 else "localhost"
PORT = int(sys.argv[2]) if len(sys.argv) > 2 else 31337

H = os.environ.get("HANDOUT_DIR", "/handout/handout")
CMD = ["qemu-x86_64", "-d", "nochain,exec", f"{H}/ld-linux-x86-64.so.2", "--library-path", H, f"{H}/challenge"]
ALPHABET = "-_{}" + string.ascii_letters + string.digits
SEM = asyncio.Semaphore(os.cpu_count() or 4)


async def count(guess: str) -> int:
    async with SEM:
        p = await asyncio.create_subprocess_exec(
            *CMD, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE
        )
        _, stderr = await p.communicate(guess.encode() + b"\n")
        return stderr.count(b"Trace ")


async def recover() -> str:
    # Wrong lengths bail out early; past the real length fgets truncates, so
    # the count stops changing.
    counts = await asyncio.gather(*(count("A" * n) for n in range(1, 64)))
    n = next(i for i in range(1, len(counts)) if counts[i] == counts[i - 1])
    template = "A" * n
    print(f"length {n}")
    # The VM checks characters from the back.
    for pos in range(n - 1, -1, -1):
        cands = [template[:pos] + c + template[pos + 1 :] for c in ALPHABET]
        scores = await asyncio.gather(*(count(c) for c in cands))
        template = max(zip(scores, cands))[1]
        print(template)
    return template


flag = asyncio.run(recover())
r = remote(HOST, PORT)
r.sendlineafter(b"Flag: ", flag.encode())
r.sendline(b"./submitter; exit")
print(r.recvall(timeout=30).decode(errors="replace"))
