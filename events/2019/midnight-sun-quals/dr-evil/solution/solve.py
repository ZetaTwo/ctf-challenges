#!/usr/bin/env python

from scapy.all import *

packets = rdpcap('output.pcap')

SOURCE_IP = '52.15.194.28'


bits = []

for packet in packets:
    if packet.haslayer(IP):
        if packet['IP'].src == SOURCE_IP:
            bits.append((packet['IP'].flags & 4)!= 0)

res = []
for i in range(0,len(bits)-8,8):
    byte = int(''.join(['1' if x else '0' for x in bits[i:i+8]]), 2)
    res.append(byte)

with open('result.txt', 'wb') as fout:
    fout.write(bytes(res))
