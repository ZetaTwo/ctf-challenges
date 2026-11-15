#!/usr/bin/env python3

from pwn import *
from arc4 import ARC4

# usage: solve.py [HOST1 PORT1 [HOST2 PORT2]]  (protector, victim)
HOST1 = sys.argv[1] if len(sys.argv) > 1 else 'oceans-shell-01.play.midnightsunctf.se'
PORT1 = int(sys.argv[2]) if len(sys.argv) > 2 else 10000
HOST2 = sys.argv[3] if len(sys.argv) > 3 else HOST1
PORT2 = int(sys.argv[4]) if len(sys.argv) > 4 else 10001

ciphertext = '81aed6885c7e24bcf6a5bc00f84f319b71f0f03fcc38e8d97ffb51903e0349a5d54d153ec9b8980637ee0b0450f6a15d23ff73f688c02b86b37bf64e02364b4497991422657525d3e01fd7a5a62c8983436c7da33b474c43249cbad81ce72278019a0cf539fd13c304e48f4cc3a19aef54781207cf2a367ac748e995b7ca268ee4ed752d12cdd6e3b87b0e820d9081cdcfcf6b909fe1ae64d8078c58fa027ad20aec4bee0ff936ee1eb7c6512afe7f5e5d447304fba1097805823427'
key1 = '9d808c9461ad5cf43f4fc6b8f6197ec1'
key2 = '84db5f4a0e0beec032294c1f81821286'

r1 = remote(HOST1, PORT1)
r1.recvuntil('Please provide your encrypted code: ')
r1.sendline(ciphertext)

r1.recvuntil('(I promise I will keep it safe): ')
r1.sendline(key1)

r1.recvuntil('Signed ciphertext: ')
signed_ciphertext = r1.recvline().decode('ascii').strip()

r1.close()


r2 = remote(HOST2, PORT2)
r2.recvuntil('Please provide your encrypted code: ')
r2.sendline(signed_ciphertext)

r2.recvuntil('to decrypt this code: ')
r2.sendline(key2)

r2.recvuntil('This was the result: ')
encoded_flag = r2.recvline().decode('ascii').strip()

r2.close()

data = [x-65 for x in encoded_flag.encode('ascii')]
data = bytes((data[i+1]<<4)|(data[i]) for i in range(0,len(data),2))
data = data.strip(b'\0')

rc4_key, rc4_c = data[:16], data[16:]
rc4 = ARC4(rc4_key)
flag = rc4.decrypt(rc4_c).decode('ascii')
print(flag)
