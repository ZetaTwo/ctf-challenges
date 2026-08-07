#!/usr/bin/env python
from __future__ import print_function
from unicorn import *
from unicorn.x86_const import *
from unicorn.arm_const import *
from unicorn.arm64_const import *
from unicorn.mips_const import *

import threading
import socket
import socketserver
import signal

import sys
import os
import random

HOST = sys.argv[1]
PORT = int(sys.argv[2])

FLAG = 'midnight{Its_shellz_all_the_w4y_d0wn}'

TIMEOUT = 1
MAX_INST = 100000
ADDRESS = 0x1000000

INSTRUCTIONS = """
Welcome to the polyglot challenge!
Your task is to create a shellcode that can run on the following architectures:
x86
x86-64
ARM
ARM64
MIPS-LE

The shellcode must run within %d second(s) and may run for at most %d cycles.
The code must perform a syscall on each platform according to the following paramters:
Syscall number: %%d
Argument 1: %%d
Argument 2: A pointer to the string "%%s"

You submit your code as a hex encoded string of max 4096 characters (2048 bytes)

Your shellcode: """ % (TIMEOUT, MAX_INST)


# https://gist.githubusercontent.com/deekayen/4148741/raw/01c6252ccc5b5fb307c1bb899c95989a8a284616/1-1000.txt
with open('1000words.txt', 'r') as fin:
    WORDS = [word.strip() for word in fin.read().strip().split()]
    WORDS = [word for word in WORDS if len(word) > 4]
print('Loaded %d words' % len(WORDS))

def generate_parameters():
    syscall_num = random.randint(1,255)
    arg1 = random.randint(0x1000, 0xFFFF)
    arg2 = random.choice(WORDS)
    return syscall_num, arg1, arg2

def hook_code(uc, address, size, user_data):
    print(">>> Tracing instruction at 0x%x, instruction size = 0x%x" %(address, size))
    # read this instruction code from memory
    tmp = uc.mem_read(address, size)
    print("*** PC = %x *** :" %(address), end="")
    for i in tmp:
        print(" %02x" %i, end="")
    print("")

def hook_block(uc, address, size, user_data):
    print(">>> Tracing basic block at 0x%x, block size = 0x%x" %(address, size))

def read_string(uc, address):
    res = ""
    read_bytes = 0
    while True:
        try:
            c = uc.mem_read(address + read_bytes, 1)[0]
        except UcError:
            return ""
        if c == 0:
            return res
        read_bytes += 1
        res += chr(c)

# callback for tracing Linux interrupt
def hook_intr(uc, intno, user_data):
    if intno != 0x80:
        print("got interrupt %x ???" %intno)
        return

    hook_syscall32(uc, user_data)
    


def hook_mips_intr(uc, intno, user_data):
    if intno != 0x11:
        print("got interrupt %x ???" %intno)
        uc.emu_stop()
        return
    
    eip = uc.reg_read(UC_MIPS_REG_PC)
    syscall_num = uc.reg_read(UC_MIPS_REG_V0)
    arg1 = uc.reg_read(UC_MIPS_REG_A0)
    arg2 = uc.reg_read(UC_MIPS_REG_A1)
    arg2str = read_string(uc, arg2)
    print("Syscall: %d, Arg1: %x, Arg2: %s" % (syscall_num, arg1, arg2str))

    if user_data['target'] == (syscall_num, arg1, arg2str):
        user_data['success'] = True
        uc.emu_stop()


def hook_arm_intr(uc, intno, user_data):
    if intno != 2:
        print("got interrupt %x ???" %intno)
        uc.emu_stop()
        return
    
    eip = uc.reg_read(UC_ARM_REG_IP)
    syscall_num = uc.reg_read(UC_ARM_REG_R7) & 0xFFFF
    arg1 = uc.reg_read(UC_ARM_REG_R0)
    arg2 = uc.reg_read(UC_ARM_REG_R1)
    arg2str = read_string(uc, arg2)
    print("Syscall: %d, Arg1: %x, Arg2: %s" % (syscall_num, arg1, arg2str))

    if user_data['target'] == (syscall_num, arg1, arg2str):
        user_data['success'] = True
        uc.emu_stop()

def hook_arm64_intr(uc, intno, user_data):
    if intno != 2:
        print("got interrupt %x ???" %intno)
        uc.emu_stop()
        return
    
    eip = uc.reg_read(UC_ARM_REG_IP)
    syscall_num = uc.reg_read(UC_ARM64_REG_X8) % 0xFFFF
    arg1 = uc.reg_read(UC_ARM64_REG_X0)
    arg2 = uc.reg_read(UC_ARM64_REG_X1)
    arg2str = read_string(uc, arg2)
    print("Syscall: %d, Arg1: %x, Arg2: %s" % (syscall_num, arg1, arg2str))

    if user_data['target'] == (syscall_num, arg1, arg2str):
        user_data['success'] = True
        uc.emu_stop()

def hook_syscall32(uc, user_data):
    eip = uc.reg_read(UC_X86_REG_EIP)
    syscall_num = uc.reg_read(UC_X86_REG_EAX)
    arg1 = uc.reg_read(UC_X86_REG_EBX)
    arg2 = uc.reg_read(UC_X86_REG_ECX)
    arg2str = read_string(uc, arg2)
    print("Syscall: %d, Arg1: %x, Arg2: %s" % (syscall_num, arg1, arg2str))

    if user_data['target'] == (syscall_num, arg1, arg2str):
        user_data['success'] = True
        uc.emu_stop()

def hook_syscall64(uc, user_data):
    eip = uc.reg_read(UC_X86_REG_RIP)
    syscall_num = uc.reg_read(UC_X86_REG_RAX)
    arg1 = uc.reg_read(UC_X86_REG_RDI)
    arg2 = uc.reg_read(UC_X86_REG_RSI)
    arg2str = read_string(uc, arg2)
    print("Syscall: %d, Arg1: %x, Arg2: %s" % (syscall_num, arg1, arg2str))

    if user_data['target'] == (syscall_num, arg1, arg2str):
        user_data['success'] = True
        uc.emu_stop()

    uc.emu_stop()

def test_i386(mode, code, target):
    if mode == UC_MODE_32:
        print("Emulate x86_32 code")
    elif mode == UC_MODE_64:
        print("Emulate x86_64 code")
    
    progress = {
        'target': target,
        'success': False
    }

    uc = Uc(UC_ARCH_X86, mode)
    uc.mem_map(ADDRESS, 2 * 1024 * 1024)
    uc.mem_write(ADDRESS, code)
    uc.reg_write(UC_X86_REG_ESP, ADDRESS + 0x200000)
    #uc.hook_add(UC_HOOK_BLOCK, hook_block)
    #uc.hook_add(UC_HOOK_CODE, hook_code)

    if mode == UC_MODE_32:
        uc.hook_add(UC_HOOK_INTR, hook_intr, progress)
        uc.hook_add(UC_HOOK_INSN, hook_syscall32, progress, 1, 0, UC_X86_INS_SYSCALL)
    elif mode == UC_MODE_64:
        uc.hook_add(UC_HOOK_INSN, hook_syscall64, progress, 1, 0, UC_X86_INS_SYSCALL)

    try:
        uc.emu_start(ADDRESS, ADDRESS + len(code), timeout=TIMEOUT * UC_SECOND_SCALE, count=MAX_INST)
        print(">>> Emulation done")
    except UcError as e:
        print("ERROR: %s" % e)
        return False
    return progress['success']

def test_arm(arch, code, target):
    uc = Uc(arch, UC_MODE_ARM)

    if arch == UC_ARCH_ARM:
        uc.reg_write(UC_ARM_REG_SP, ADDRESS + 0x200000)
        print("Emulate ARM code")
    elif arch == UC_ARCH_ARM64:
        uc.reg_write(UC_ARM64_REG_SP, ADDRESS + 0x200000)
        print("Emulate ARM64 code")

    progress = {
        'target': target,
        'success': False
    }

    uc.mem_map(ADDRESS, 2 * 1024 * 1024)
    uc.mem_write(ADDRESS, code)
    #uc.hook_add(UC_HOOK_BLOCK, hook_block)
    #uc.hook_add(UC_HOOK_CODE, hook_code)
    if arch == UC_ARCH_ARM:
        uc.hook_add(UC_HOOK_INTR, hook_arm_intr, progress)
    elif arch == UC_ARCH_ARM64:
        uc.hook_add(UC_HOOK_INTR, hook_arm64_intr, progress)
    try:
        uc.emu_start(ADDRESS, ADDRESS + len(code), timeout=TIMEOUT * UC_SECOND_SCALE, count=MAX_INST)
        print(">>> Emulation done")
    except UcError as e:
        print("ERROR: %s" % e)
        return False
    return progress['success']

def test_mips(code, target):
    print("Emulate MIPS code")

    progress = {
        'target': target,
        'success': False
    }

    uc = Uc(UC_ARCH_MIPS, UC_MODE_32 + UC_MODE_LITTLE_ENDIAN)
    uc.mem_map(ADDRESS, 2 * 1024 * 1024)
    uc.mem_write(ADDRESS, code)
    uc.reg_write(UC_MIPS_REG_SP, ADDRESS + 0x200000)
    #uc.hook_add(UC_HOOK_BLOCK, hook_block)
    #uc.hook_add(UC_HOOK_CODE, hook_code)
    uc.hook_add(UC_HOOK_INTR, hook_mips_intr, progress)
    
    try:
        uc.emu_start(ADDRESS, ADDRESS + len(code), timeout=TIMEOUT * UC_SECOND_SCALE, count=MAX_INST)
        print(">>> Emulation done")
    except UcError as e:
        print("ERROR: %s" % e)
        return False
    return progress['success']


class ChallengeServerHandler(socketserver.BaseRequestHandler):

    def handle(self):
        self.request.settimeout(10)
        target = generate_parameters()
        self.request.send((INSTRUCTIONS % target).encode('ascii'))
        
        try:
            shellcode = str(self.request.recv(4096), 'ascii').strip()
            shellcode = bytes.fromhex(shellcode)

        except socket.timeout as e:
            self.request.sendall("\nToo slow. Try again!\n".encode('ascii'))
            self.request.close()
            return False
            
        except ValueError as e:
            self.request.sendall("\nError decoding shellcode, invalid hex string\n".encode('ascii'))
            self.request.close()
            return False
        
        except Exception as e:
            self.request.sendall("\nUnknown error. Please contact admin.\n".encode('ascii'))
            self.request.close()
            return False
        
        results = {
            'x86': test_i386(UC_MODE_32, shellcode, target),
            'x86-64': test_i386(UC_MODE_64, shellcode, target),
            'ARM': test_arm(UC_ARCH_ARM, shellcode, target),
            'ARM64': test_arm(UC_ARCH_ARM64, shellcode, target),
            'MIPS': test_mips(shellcode, target),
        }

        response = "Results:\n"
        for k,v in results.items():
            response += "%s: %s\n" % (k, 'Success' if v else 'Failure')
        
        if all(results.values()):
            response += "\nCongratulations! Here is your flag: %s\n" % FLAG
        else:
            response += "\nYour shellcode didn't work on all platforms. Try again!\n"
        
        self.request.sendall(response.encode('ascii'))

class ThreadedTCPServer(socketserver.ThreadingMixIn, socketserver.TCPServer):
    allow_reuse_address = True

if __name__ == "__main__":
    server = ThreadedTCPServer((HOST, PORT), ChallengeServerHandler)
    ip, port = server.server_address
    server_thread = threading.Thread(target=server.serve_forever)
    server_thread.daemon = True
    server_thread.start()
    
    print("Server started on %s:%d" % (HOST, PORT))
    try:
        server_thread.join()
    except KeyboardInterrupt:
        print("Exiting")
        server.shutdown()
        server.server_close()
