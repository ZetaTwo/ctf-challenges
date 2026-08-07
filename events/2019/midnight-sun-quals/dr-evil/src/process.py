#!/usr/bin/env python

from scapy.all import *

packets = rdpcap('input.pcap')

with open('message.txt', 'rb') as fin:
    message = fin.read()
SOURCE_IP = '52.15.194.28'

def text2bits(m):
    res = []
    for c in m:
        res += [int(x) for x in list(format(c, '08b'))]
    return res

bits = text2bits(message)

for packet in packets:
    if packet.haslayer(IP):
        if len(bits) > 0 and packet['IP'].src == SOURCE_IP:
            bit, bits = bits[0], bits[1:]
            if bit == 1:
                packet['IP'].flags |= 4
    wrpcap('output.pcap', packet, append=True)
