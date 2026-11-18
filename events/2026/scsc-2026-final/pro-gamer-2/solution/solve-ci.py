#!/usr/bin/env python3
"""CI solver for Pro Gamer 2 (SCSC 2026 Final).

challenge.gb is a Game Boy ROM whose flag is XOR-encrypted with a keystream
derived from a secret direction sequence (N/E/S/W). The intended solve is to
find that sequence by playing the game; the author's solve-aali.lua
brute-forces it inside mGBA. That's far too slow for CI (4^SEQ_LEN tries,
each many emulated frames), so we break the cipher statically instead.

The encryption (from src/checker.c / gen_flag.py) is periodic with period
SEQ_LEN:

    enc[i] = flag[i] ^ derive_key(i % SEQ_LEN, dir[i % SEQ_LEN])
    derive_key(step, dir) = (((dir+1)*0x5D) ^ (step*0x37) ^ 0xAB) & 0xFF

So each key column i % SEQ_LEN has only four possible values (dir in 0..3).
We read the encrypted flag out of ROM bank 2 (it sits just after the
plaintext magic prefix), then for each period and length pick, per column,
the dir(s) that keep every byte in the flag charset, and keep the one
decoding that starts with the known SCSC{ prefix and ends with a single }.
That recovers the flag uniquely without an emulator.
"""
import itertools
import string
import sys

CHARSET = set((string.ascii_letters + string.digits + "_{}").encode())
PREFIX = b"SCSC{"
MAGIC = b"SCSC"            # plaintext flag prefix stored in the ROM
MAX_FLAG_LEN = 49          # gen_flag.py's WRAM routine limit
MAX_SEQ_LEN = 16


def derive_key(step, direction):
    return (((direction + 1) * 0x5D) ^ (step * 0x37) ^ 0xAB) & 0xFF


def recover(window):
    for seq_len in range(1, MAX_SEQ_LEN + 1):
        for flag_len in range(len(PREFIX) + 1, min(MAX_FLAG_LEN, len(window)) + 1):
            columns = []
            ok = True
            for s in range(seq_len):
                positions = [i for i in range(flag_len) if i % seq_len == s]
                if not positions:
                    columns.append([0])
                    continue
                dirs = [d for d in range(4)
                        if all(window[i] ^ derive_key(s, d) in CHARSET for i in positions)]
                if not dirs:
                    ok = False
                    break
                columns.append(dirs)
            if not ok:
                continue
            for combo in itertools.product(*columns):
                out = bytes(window[i] ^ derive_key(i % seq_len, combo[i % seq_len])
                            for i in range(flag_len))
                if out[:5] == PREFIX and out.endswith(b"}") and b"}" not in out[:-1]:
                    return out
    return None


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "/handout/challenge.gb"
    rom = open(path, "rb").read()
    # The encrypted flag follows the plaintext magic prefix in ROM bank 2.
    start = 0
    while True:
        i = rom.find(MAGIC, start)
        if i < 0:
            break
        start = i + 1
        flag = recover(rom[i + len(MAGIC):i + len(MAGIC) + MAX_FLAG_LEN])
        if flag:
            print(flag.decode())
            return
    sys.exit("flag not recovered")


if __name__ == "__main__":
    main()
