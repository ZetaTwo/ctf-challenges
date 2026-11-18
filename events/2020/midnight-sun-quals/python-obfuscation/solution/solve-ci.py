#!/usr/bin/env python3
"""CI solver for pysonIVY / python-obfuscation (Midnight Sun 2020 Quals).

The handout malware.pyc is an obfuscated Python 3.7 unpacker: it RC4-decrypts
an embedded PAYLOAD (a marshalled code object) under a key derived from the
username, runs it, and the payload prompts for an "override code". Entering
the right code only prints a "not implemented" stub — the flag is the
override code itself, recovered by reversing the payload's check (hence the
flag: ..._ch3ck_dat_d3compilati0n).

Fully static, no interaction:
  1. exec the pyc module with __name__ != "__main__" (skips the interactive
     block) to recover the embedded PAYLOAD base64 string.
  2. Brute-force the 6-char username: the first four are fixed to the
     obvious "plc_" (a small cheat that also avoids marshal.loads eating
     garbage), the last two are searched. RC4 here has the author's bug
     (i/j not reset before the keystream loop), reproduced below.
  3. marshal.loads the decrypted payload code object and read its one
     base64 constant.
  4. The payload accepts `code` iff b64encode(c ^ 0x42 for c in code) equals
     that constant, so the flag is b64decode(constant) xored back with 0x42.
"""
import base64
import itertools
import marshal
import string
import sys
import types


def rc4_buggy(data, key):
    S = list(range(256))
    j = 0
    for i in range(256):
        j = (j + S[i] + key[i % len(key)]) % 256
        S[j], S[i] = S[i], S[j]
    # author's bug: i and j carry over from the KSA loop (not reset to 0)
    out = []
    for b in data:
        i = (i + 1) % 256
        j = (j + S[i]) % 256
        S[j], S[i] = S[i], S[j]
        out.append(S[(S[i] + S[j]) % 256] ^ b)
    return bytes(out)


def extract_payload(pyc_path):
    with open(pyc_path, "rb") as f:
        f.read(16)  # Python 3.7 .pyc header
        code = marshal.loads(f.read())
    ns = {"__name__": "notmain", "__builtins__": __builtins__}
    try:
        exec(code, ns)
    except Exception:
        pass
    for v in ns.values():
        if isinstance(v, str) and len(v) > 200:
            return v
    raise RuntimeError("PAYLOAD not found in pyc")


def recover_payload_code(payload_b64):
    enc = base64.b64decode(payload_b64)
    alpha = "_-" + string.digits + string.ascii_lowercase
    for c2 in itertools.product(alpha, repeat=2):
        username = "plc_" + "".join(c2)
        key = __import__("hashlib").sha256(
            bytes(0x42 ^ i ^ x for i, x in enumerate(username.encode()[:6]))
        ).hexdigest().encode()
        try:
            code = marshal.loads(rc4_buggy(enc, key))
        except Exception:
            continue
        if isinstance(code, types.CodeType):
            return code
    raise RuntimeError("username not found")


def main():
    pyc = sys.argv[1] if len(sys.argv) > 1 else "/handout/malware.pyc"
    code = recover_payload_code(extract_payload(pyc))
    consts = [c for c in code.co_consts if isinstance(c, str)]
    for c in consts:
        try:
            raw = base64.b64decode(c, validate=True)
        except Exception:
            continue
        flag = bytes(b ^ 0x42 for b in raw).decode("latin1")
        if flag.startswith("midnight{") and flag.endswith("}"):
            print(flag)
            return
    raise RuntimeError("flag constant not found")


if __name__ == "__main__":
    main()
