#!/usr/bin/env python3

from pwn import *
from reference import AES_GCM_SIV
from arc4 import ARC4

#X86_CODE64 = b"\x41\xBC\x3B\xB0\x28\x2A\x49\x0F\xC9\x90\x4D\x0F\xAD\xCF\x49\x87\xFD\x90\x48\x81\xD2\x8A\xCE\x77\x35\x48\xF7\xD9\x4D\x29\xF4\x49\x81\xC9\xF6\x8A\xC6\x53\x4D\x87\xED\x48\x0F\xAD\xD2\x49\xF7\xD4\x48\xF7\xE1\x4D\x19\xC5\x4D\x89\xC5\x48\xF7\xD6\x41\xB8\x4F\x8D\x6B\x59\x4D\x87\xD0\x68\x6A\x1E\x09\x3C\x59"
context(arch='amd64', os='linux')
X86_CODE64 = asm('rdtsc')
X86_CODE64 = asm('ret')
X86_CODE64 = asm('mov rsi, 0xF000000; mov rdi, 0x3000000; mov rcx, 0x1000; cld; rep movsb')


X86_CODE64 = asm('mov rsi, 0x2000000; mov rdi, 0x3000000; mov rcx, 0x1000; cld; rep movsb; ret')

print(X86_CODE64.hex())

X86_CODE64 = asm("""
mov rsi, 0xF000000
mov rdi, 0x3000000
mov rcx, 0x200
loop1:
dec rcx
jz end

mov ax, [rsi]
inc rsi

mov bx, ax
and bx, 0xF
add bx, 65
mov [rdi], bx
inc rdi

shr ax, 4
and ax, 0xF
add ax, 65
mov [rdi], ax
inc rdi

jmp loop1
end:
ret
""")

print(X86_CODE64.hex())
print(asm('jmp $+34').hex())

# Benign: 48c7c60000000248c7c70000000348c7c100100000fcf3a4
# Malicious: 48c7c60000000f48c7c70000000348c7c10002000048ffc97421668b066689c36683e30f66891f66c1e8046683e00f48ffc76689074883c602ebdac3

#                                                                                                            48c7c60000000f48c7c70000000348c7 c10002000048ffc9742b668b0648ffc6 6689c36683e30f6683c34166891f48ff c766c1e8046683e00f6683c041668907 48ffc7ebd0c390909090909090909090
# Target: eb30???????????????????????????? ???????????????????????????????? 90909090909090909090909090909090 48c7c60000000f48c7c70000000348c7 c10002000048ffc9742b668b0648ffc6 6689c36683e30f6683c34166891f48ff c766c1e8046683e00f6683c041668907 48ffc7ebd0c390909090909090909090
# Target: 48c7c60000000248c7c70000000348c7 c100100000fcf3a4c390909090909090

"""
84db5f4a0e0beec032294c1f81821286
9d808c9461ad5cf43f4fc6b8f6197ec1


Created fragile ciphertext:
81aed6885c7e24bcf6a5bc00f84f319b71f0f03fcc38e8d97ffb51903e0349a5d54d153ec9b8980637ee0b0450f6a15d23ff73f688c02b86b37bf64e02364b4497991422657525d3e01fd7a5a62c8983436c7da33b474c43249cbad81ce72278019a0cf539fd13c304e48f4cc3a19aef54781207cf2a367ac748e995b7ca268ee4ed752d12cdd6e3b87b0e820d9081cdcfcf6b909fe1ae64d8078c58fa027ad20aec4bee0ff936ee1eb7c6512afe7f5e5d447304fba1097805823427
Decryption successful:
eb2b14a0516dc00d2bdfde5653b8a4b446a1c0bb82702b6a769825f3caecbfe99090909090909090909090909090909048c7c60000000f48c7c70000000348c7c10002000048ffc9742b668b0648ffc66689c36683e30f6683c34166891f48ffc766c1e8046683e00f6683c04166890748ffc7ebd0c390909090909090909090c812f75f354f5619dd260cbd5093b9e31679498c97b4a5c3c5acef7e084d2fea
Decryption successful:
48c7c60000000248c7c70000000348c7c100100000fcf3a4c390909090909090a3df39a6ccec30935d97a82a2b66174ac0121b0bf5066b40db981a4245a044f53ffcee37a8b2c487ca361809005eb68353afb696e67b0a918156bfcfc12b674ca7426284cd64d35763d17e977c428c914653f7f1c751f9f6820aea6c2cb8087cf9758a8165b1a4296bb884e9a5ea5fa25cdea359f6bced0e58a986a10d4a7afb

"""

key1 = bytes.fromhex('84db5f4a0e0beec032294c1f81821286')
key2 = bytes.fromhex('9d808c9461ad5cf43f4fc6b8f6197ec1')
#nonce = bytes.fromhex('0d4c66050de9c49163327992')
ciphertext = bytes.fromhex('81aed6885c7e24bcf6a5bc00f84f319b71f0f03fcc38e8d97ffb51903e0349a5d54d153ec9b8980637ee0b0450f6a15d23ff73f688c02b86b37bf64e02364b4497991422657525d3e01fd7a5a62c8983436c7da33b474c43249cbad81ce72278019a0cf539fd13c304e48f4cc3a19aef54781207cf2a367ac748e995b7ca268ee4ed752d12cdd6e3b87b0e820d9081cdcfcf6b909fe1ae64d8078c58fa027ad20aec4bee0ff936ee1eb7c6512afe7f5e5d447304fba1097805823427')
nonce, ciphertext = ciphertext[:12], ciphertext[12:]

aes = AES_GCM_SIV(key1, nonce)
m1 = aes.decrypt(ciphertext, b'')
print(m1.hex())

aes = AES_GCM_SIV(key2, nonce)
m2 = aes.decrypt(ciphertext, b'')
print(m2.hex())

print(disasm(m1))

print('-'*20)

print(disasm(m2))

"""
EEPFMDAACNHNOAMIFDDAAAAAAA

45f444f4f5255405c4143454000000002cd3d3637cdfdf71e9dd0362cc65824150fa3cb23900
"""

pseudo_hex = 'EFPEEEPEPFCFFEAFMEBEDEFEAAAAAAAACMNDNDGDHMNPNPHBOJNNADGCMMGFICEBFAPKDMLCDJAA'
data = [x-65 for x in pseudo_hex.encode('ascii')]
data = bytes((data[i+1]<<4)|(data[i]) for i in range(0,len(data),2))
print(data.hex())
rc4_key, rc4_c = data[:16], data[16:]
rc4 = ARC4(rc4_key)
flag = rc4.decrypt(rc4_c)
print(flag)
