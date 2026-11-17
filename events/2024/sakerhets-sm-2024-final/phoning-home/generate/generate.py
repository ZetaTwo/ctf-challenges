#!/usr/bin/env python3
# CI handout generator. The original handout (victim/c2/dumper via
# docker-compose, headless Chrome) is kept for reference but needs external
# internet and a 3-container setup. This rebuilds an equivalent capture.pcap
# deterministically and offline: the real HTTP malware download, the real
# RC4-encrypted C2 exchange (identical protocol to c2/server.py + malware.py),
# and synthetic-but-plausible DNS + HTTPS browsing noise.
import struct
import subprocess
import sys
import time
import zlib

from scapy.all import DNS, DNSQR, DNSRR, IP, TCP, UDP, Ether, Raw, wrpcap

VICTIM = "10.13.37.2"
C2 = "10.13.37.80"
RESOLVER = "10.13.37.1"
HTTP_PORT = 80
C2_PORT = 5000

# The protocol, byte-for-byte from c2/server.py and c2/malware.py.
COMMANDS = ["id", "ls /etc", "cat /etc/passwd", "ps", "cat flag.txt"]
NOISE_SITES = ["www.python.org", "www.google.com", "www.svt.se", "www.inet.se", "www.kodsport.se"]
NOISE_IPS = ["151.101.0.223", "142.250.74.4", "23.33.28.12", "104.18.2.1", "185.47.128.10"]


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


class Flow:
    """Emits a plausible TCP stream (handshake + PSH segments + teardown)."""

    def __init__(self, cip, cport, sip, sport, t0):
        self.cip, self.cport, self.sip, self.sport = cip, cport, sip, sport
        self.cseq, self.sseq = 1000, 5000
        self.t = t0
        self.pkts = []

    def _emit(self, src, sport, dst, dport, flags, seq, ack, payload=b""):
        self.t += 0.03
        p = Ether() / IP(src=src, dst=dst) / TCP(sport=sport, dport=dport, flags=flags, seq=seq, ack=ack)
        if payload:
            p = p / Raw(payload)
        p.time = self.t
        self.pkts.append(p)

    def handshake(self):
        self._emit(self.cip, self.cport, self.sip, self.sport, "S", self.cseq, 0)
        self._emit(self.sip, self.sport, self.cip, self.cport, "SA", self.sseq, self.cseq + 1)
        self.cseq += 1
        self.sseq += 1
        self._emit(self.cip, self.cport, self.sip, self.sport, "A", self.cseq, self.sseq)

    def send(self, from_client, payload):
        if from_client:
            self._emit(self.cip, self.cport, self.sip, self.sport, "PA", self.cseq, self.sseq, payload)
            self.cseq += len(payload)
            self._emit(self.sip, self.sport, self.cip, self.cport, "A", self.sseq, self.cseq)
        else:
            self._emit(self.sip, self.sport, self.cip, self.cport, "PA", self.sseq, self.cseq, payload)
            self.sseq += len(payload)
            self._emit(self.cip, self.cport, self.sip, self.sport, "A", self.cseq, self.sseq)

    def teardown(self):
        self._emit(self.cip, self.cport, self.sip, self.sport, "FA", self.cseq, self.sseq)
        self._emit(self.sip, self.sport, self.cip, self.cport, "FA", self.sseq, self.cseq + 1)


def dns_noise(t0):
    pkts = []
    t = t0
    for host, ip in zip(NOISE_SITES, NOISE_IPS):
        t += 0.05
        q = Ether() / IP(src=VICTIM, dst=RESOLVER) / UDP(sport=40000, dport=53) / DNS(rd=1, qd=DNSQR(qname=host))
        q.time = t
        pkts.append(q)
        t += 0.02
        r = (
            Ether()
            / IP(src=RESOLVER, dst=VICTIM)
            / UDP(sport=53, dport=40000)
            / DNS(qr=1, rd=1, ra=1, qd=DNSQR(qname=host), an=DNSRR(rrname=host, rdata=ip))
        )
        r.time = t
        pkts.append(r)
    return pkts


def https_noise(t0):
    pkts = []
    t = t0
    port = 44300
    for ip in NOISE_IPS:
        f = Flow(VICTIM, port, ip, 443, t)
        f.handshake()
        f.send(True, b"\x16\x03\x01\x00\x80")  # TLS record header stub (ClientHello-ish)
        f.send(False, b"\x16\x03\x03\x00\x40")  # ServerHello-ish
        f.send(True, bytes(600))
        f.teardown()
        pkts += f.pkts
        t = f.t + 0.3
        port += 1
    return pkts


def main(out):
    with open("flag.txt", "w") as fh:
        fh.write(sys.argv[2] if len(sys.argv) > 2 else "SSM{apt_ph0ne_h0m3}")

    with open("malware.py", "rb") as fh:
        malware = fh.read()

    bucket = int(time.time()) // 10
    base = bucket * 10 + 1.0

    pkts = []
    pkts += dns_noise(base - 25)
    pkts += https_noise(base - 20)

    # HTTP GET /phone -> the malware body (what players extract from the pcap).
    http = Flow(VICTIM, 50000, C2, HTTP_PORT, base - 2.0)
    http.handshake()
    http.send(True, b"GET /phone HTTP/1.1\r\nHost: c2\r\nUser-Agent: python-requests/2.31.0\r\nAccept: */*\r\n\r\n")
    hdr = b"HTTP/1.0 200 OK\r\nContent-Type: text/plain\r\nContent-Length: %d\r\n\r\n" % len(malware)
    http.send(False, hdr + malware)
    http.teardown()
    pkts += http.pkts

    # The RC4 C2 channel. Both ends share one keystream consumed in lockstep:
    # session key, then cmd1, res1, cmd2, res2, ...
    session_key = bytes(i * 37 % 256 for i in range(16))
    session_key_enc = bytes(x ^ 0x42 for x in session_key)
    rc4 = rc4_stream(rc4_init(struct.pack("<Q", bucket) + session_key))

    flow = Flow(VICTIM, 49999, C2, C2_PORT, base)
    flow.handshake()
    flow.send(False, session_key_enc)
    for cmd in COMMANDS:
        flow.send(False, bytes(x ^ y for x, y in zip(rc4, cmd.encode())))
        result = subprocess.check_output(cmd, shell=True)
        comp = zlib.compress(result)
        flow.send(True, bytes(x ^ y for x, y in zip(rc4, comp)))
    flow.teardown()
    pkts += flow.pkts

    pkts.sort(key=lambda p: p.time)
    wrpcap(out, pkts)
    print(f"wrote {out}: {len(pkts)} packets, C2 bucket {bucket}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "capture.pcap")
