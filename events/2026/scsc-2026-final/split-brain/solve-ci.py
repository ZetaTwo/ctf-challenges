#!/usr/bin/env python3
# CI consistency check: the binary is a crackme that validates the flag inside
# a custom multi-process VM and prints "Correct!". Its pipe handling is buggy,
# so it must be driven over a PTY rather than piped stdin.
import os
import pty
import select
import shutil
import subprocess
import time

binary = shutil.copy("/handout/build/split-brain", "/tmp/split-brain")
subprocess.run(["chmod", "+x", binary], check=True)

FLAG = b"SCSC{1nsan3_iN_th3_Split_brainz}\n"

pid, fd = pty.fork()
if pid == 0:
    os.execv(binary, [binary])

time.sleep(0.3)
os.write(fd, FLAG)
out = b""
deadline = time.time() + 60
while time.time() < deadline:
    r, _, _ = select.select([fd], [], [], 1)
    if r:
        try:
            data = os.read(fd, 4096)
        except OSError:
            break
        if not data:
            break
        out += data
    elif os.waitpid(pid, os.WNOHANG)[0]:
        break

print(out.decode(errors="replace"))
