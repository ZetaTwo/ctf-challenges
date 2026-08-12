#!/usr/bin/env python3

import sys
import random

if len(sys.argv) != 2:
    print("Usage: %s <asm-file>" % sys.argv[0])
    sys.exit(1)

INS = ['movq', 'movl', 'movzbl', 'movsbl', 'xorl', 'xorb', 'orl', 'addq']


def print_ob1(i,j):
    for _ in range(4):
        print('push %rax')
        print('mov %rbx, %rax')
        print('mov %rcx, %rbx')
        print('mov %rdx, %rcx')
        print('pop %rdx')

def print_ob2(i,j):
    print('xor %rax, %rbx')
    print('xor %rbx, %rax')
    print('xor %rax, %rbx')
    print('xor %rax, %rbx')
    print('xor %rbx, %rax')
    print('xor %rax, %rbx')

def print_ob3(i,j):
    print('push %rax')

    print('mov $0xdeadbeef, %rax')
    print('push %rax')
    print('mov $0xcafebabe, %rax')
    print('push %rax')
    print('mov $0xfeedf00d, %rax')
    print('push %rax')
    print('mov $0x10101010, %rax')
    print('push %rax')
    print('add $32, %rsp')

    print('pop %rax')

def print_ob4(i,j):
    print('push %rax')
    print('movq -24(%rbp), %rax')
    print('movzbl  (%rax), %eax')
    print('cmp $%d, %%rax' % random.randint(127,255))
    
    print('jne .SKIP%d_%d' % (i,j))
    print('mov $13, %rax')
    print('push %rbx')
    print('push %rax')
    print('mov $%d, %%rax' % random.randint(1000,10000))
    print('push %rax')
    print('.SKIP%d_%d:' % (i,j))
    
    print('pop %rax')

OBFUSCATIONS = [
    print_ob1,
    print_ob2,
    print_ob3,
    print_ob4,
]

with open(sys.argv[1], 'r') as fin:
    i = 0
    for line in fin:
        i += 1
        print(line.strip('\n'))
        tokenized = line.strip().split()
        if tokenized[0] in INS and i > 30:
            for j in range(random.randint(100, 300)):
                random.choice(OBFUSCATIONS)(i,j)

