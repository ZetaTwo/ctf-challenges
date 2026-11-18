#!/usr/bin/env python3
"""CI solver for copy-protection (Säkerhets-SM 2020).

The service hands us a patch (offset/value triples), applies it to its own
`zeta-cryptor-pro` binary and checks the result still encrypts correctly
under the demo license (which caps messages at 10 chars while the server
tests 30-70). The binary SHA-512-hashes its own .text at startup, so any
patch must also neutralise the tamper detection:

  * validate_integrity(): force its memcmp branch to "equal" (return 1);
  * the 8 inline hash-word checks in main: make each `je skip` unconditional
    so the harmful op that corrupts the crypto is skipped;
  * the message-length check: make `jae ok` unconditional.

We compute these sites from the handout binary itself (by pattern, not fixed
offsets) so a recompiled binary still works. .text has sh_addr == sh_offset,
so a vaddr is already the file offset the server patches.
"""
import struct
import sys

import capstone
from pwn import ELF, context, remote

context.log_level = "error"


def find_patches(path):
    e = ELF(path, checksec=False)
    rt = e.symbols["runtime_hash"]
    sec = e.get_section_by_name(".text")
    base, data = sec["sh_addr"], sec.data()
    assert base == sec["sh_offset"], "vaddr != file offset; mapping needed"

    md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
    md.detail = True
    insns = list(md.disasm(data, base))

    def rip_ref(ins):
        for op in ins.operands:
            if op.type == capstone.x86.X86_OP_MEM and op.mem.base == capstone.x86.X86_REG_RIP:
                return ins.address + ins.size + op.mem.disp
        return None

    JCC = set(range(0x70, 0x80))
    patches = {}

    # The 8 hash-word checks + validate_integrity's memcmp branch: a short Jcc
    # right after a cmp/test, with a runtime_hash reference just before it.
    for i, ins in enumerate(insns):
        if data[ins.address - base] not in JCC:
            continue
        if i == 0 or insns[i - 1].mnemonic not in ("cmp", "test"):
            continue
        if any(
            (r := rip_ref(insns[j])) is not None and rt <= r < rt + 0x40
            for j in range(max(0, i - 6), i)
        ):
            patches[ins.address] = 0xEB

    # The message-length check: the Jcc guarding the "Sorry, your license"
    # reject branch.
    rodata = e.get_section_by_name(".rodata")
    idx = rodata.data().find(b"Sorry, your license")
    assert idx != -1, "reject string not found"
    sorry = rodata["sh_addr"] + idx
    si = next(i for i, ins in enumerate(insns) if rip_ref(ins) == sorry)
    for j in range(si, -1, -1):
        if data[insns[j].address - base] in JCC:
            patches[insns[j].address] = 0xEB
            break

    return patches


def main():
    host, port = sys.argv[1], int(sys.argv[2])
    patches = find_patches("/handout/zeta-cryptor-pro")
    patch_hex = b"".join(
        struct.pack("<HB", off, val) for off, val in sorted(patches.items())
    ).hex()

    io = remote(host, port)
    io.recvuntil(b"Please give me the patch:")
    io.sendline(patch_hex.encode())
    data = io.recvall(timeout=180)
    sys.stdout.write(data.decode("latin1"))


if __name__ == "__main__":
    main()
