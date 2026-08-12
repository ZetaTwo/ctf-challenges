#!/usr/bin/env python3

import subprocess
import string

target = '../challenge/src/challenge'
pin = ['/home/zetatwo/tools/pin/pin', '-t', '/home/zetatwo/tools/pin/source/tools/ManualExamples/obj-intel64/inscount2.so']

def attempt(flag):
    argv = pin + ['--', target]
    p = subprocess.Popen(argv, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL)
    p.communicate((flag + '\n').encode())
    p.wait()
    with open('inscount.out', 'r') as fin:
        return int(fin.read().split()[1])

if False:
    best = 0
    bestlen = None
    for flaglen in range(1, 100):
        count = attempt('A'*flaglen)
        print(flaglen, count)
        if count > best:
            best = count
            bestlen = flaglen
    print(f'Flag length: {bestlen}')

"""
...
26 179682
27 179879
28 180074
29 180273
30 180470
31 214045
32 214045
33 214045
34 214045
35 214045
...
"""

flaglen = 31
flag = ''
alphabet = sorted(set(string.printable) - set(string.whitespace))
while len(flag) < flaglen:
    best = 0
    best_c = None
    for cand_c in alphabet:
        cand = cand_c + flag
        cand = cand.rjust(flaglen, 'A')
        print(cand)
        score = attempt(cand)
        if score > best:
            print(score, cand_c, flag)
            best_c = cand_c
            best = score
    flag = best_c + flag

print(flag)
