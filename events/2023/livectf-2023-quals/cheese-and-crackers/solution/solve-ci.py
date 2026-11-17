#!/usr/bin/env python3
# CI solver for cheese-and-crackers. Each of 20 rounds sends a freshly built
# crackme whose char-by-char password check is RC4-obfuscated and only
# decrypted into an mmap'd buffer at runtime, then invoked via `call <reg>`.
# For each sample we break on that indirect call, read the decrypted checker out
# of memory, and recover the password from its per-char `cmp ...,imm` sequence.
import base64
import re
import sys
import tempfile

from capstone import Cs, CS_ARCH_X86, CS_MODE_64
from libdebug import debugger
from pwn import ELF, remote, context

context.log_level = "error"
HOST = sys.argv[1] if len(sys.argv) > 1 else "localhost"
PORT = int(sys.argv[2]) if len(sys.argv) > 2 else 31337
md = Cs(CS_ARCH_X86, CS_MODE_64)


def solve_sample(data: bytes) -> bytes:
    path = tempfile.NamedTemporaryFile(prefix="chall", delete=False).name
    open(path, "wb").write(data)
    import os
    os.chmod(path, 0o755)

    elf = ELF(path, checksec=False)
    entry = elf.entrypoint
    code = elf.read(entry, 0x1000)

    # find the indirect call (call <reg>) that invokes the decrypted checker
    call_addr = reg = None
    for ins in md.disasm(code, entry):
        if ins.mnemonic == "call" and not ins.op_str.startswith("0x"):
            call_addr, reg = ins.address, ins.op_str
            break

    d = debugger(path)
    pipe = d.run()
    d.breakpoint(call_addr, file="binary")
    pipe.send(b"\n")          # empty password so the read returns and we reach the call
    d.cont()
    target = getattr(d.regs, reg)
    dumped = d.memory[target, 0x1000]
    d.kill()
    d.terminate()

    # the decrypted checker: first cmp is the length check, the rest are chars
    chars = []
    for ins in md.disasm(dumped, target):
        if ins.mnemonic == "cmp":
            chars.append(int(ins.op_str.split(",")[-1].strip(), 16))
        elif ins.mnemonic == "ret":
            break
    return bytes(chars[1:])


io = remote(HOST, PORT)
while True:
    line = io.recvline().decode(errors="replace").strip()
    if line.startswith("Crackme: "):
        data = base64.b64decode(line.split(":", 1)[1])
        password = solve_sample(data)
        io.recvuntil(b"Password: ")
        io.sendline(password)
    elif "flag" in line.lower() or "LiveCTF{" in line:
        print(line)
        break
    elif "Incorrect" in line or "failed" in line:
        print("FAILED:", line)
        break
