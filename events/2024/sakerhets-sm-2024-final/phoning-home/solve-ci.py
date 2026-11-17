#!/usr/bin/env python3
# Recovers the flag from the C2 capture, as a player would:
#   1. find the TCP stream on port 5000 (the C2 channel);
#   2. the first message is the session key XOR 0x42;
#   3. the RC4 key is pack('<Q', time//10) + session_key, with the time taken
#      from the capture (brute-force the few adjacent 10s buckets);
#   4. decrypt the alternating command/result messages; results are zlib'd.
import struct
import sys
import zlib

from scapy.all import TCP, rdpcap

PCAP = sys.argv[1] if len(sys.argv) > 1 else "/handout/capture.pcap"
C2_PORT = 5000


def rc4_init(key):
    s = list(range(256))
    i = 0
    for j in range(256):
        i = (i + s[j] + key[j % len(key)]) & 0xFF
        s[j], s[i] = s[i], s[j]
    return s


def rc4_stream(s):
    i = j = 0
    while True:
        i = (1 + i) % 256
        j = (s[i] + j) % 256
        s[j], s[i] = s[i], s[j]
        yield s[(s[i] + s[j]) % 256]


pkts = [p for p in rdpcap(PCAP) if p.haslayer(TCP) and bytes(p[TCP].payload)]
stream = [p for p in pkts if C2_PORT in (p[TCP].sport, p[TCP].dport)]
stream.sort(key=lambda p: p.time)
messages = [bytes(p[TCP].payload) for p in stream]
assert messages, "no C2 traffic on port 5000"

session_key = bytes(x ^ 0x42 for x in messages[0])
t0 = int(stream[0].time)

for bucket in range(t0 // 10 - 2, t0 // 10 + 3):
    rc4 = rc4_stream(rc4_init(struct.pack("<Q", bucket) + session_key))
    out = []
    ok = True
    for i, msg in enumerate(messages[1:]):
        dec = bytes(x ^ y for x, y in zip(rc4, msg))
        if i % 2 == 0:  # command
            if not all(32 <= c < 127 for c in dec):
                ok = False
                break
            out.append(dec.decode())
        else:  # result (zlib-compressed)
            try:
                out.append(zlib.decompress(dec).decode(errors="replace"))
            except zlib.error:
                ok = False
                break
    if ok:
        text = "\n".join(out)
        print(text)
        if "SSM{" in text:
            start = text.index("SSM{")
            print(text[start : text.index("}", start) + 1])
        break
