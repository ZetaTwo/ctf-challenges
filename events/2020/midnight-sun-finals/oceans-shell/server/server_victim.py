#!/usr/bin/env python3

import sys
if sys.version_info.major < 3:
    print('ERROR: This challenge should be run in Python 3')
    sys.exit(1)

from server_common import decrypt_code, run_emulator, sign_ciphertext, validate_ciphertext
from emulator import MESSAGE_ADDRESS, OUT_ADDRESS, SECRET_ADDRESS

print('Hello and welcome!')
print('I have heard that you have a program that you want me to run for you.')
print('I expect your program to be submitted in the form of x86-64 shellcode encrypted with AES-GCM-SIV and hex encoded')
print('Furthermore, I expect your program to take the null-terminated message stored at address %#10x and copy it to the output address %#10x' % (MESSAGE_ADDRESS, OUT_ADDRESS))
print('')
print('Since my henchmen have checked the code I will just assume that you are not touching the secrets at address %#10x. Do not misuse this trust.' % SECRET_ADDRESS)
encrypted_code_hex = input('Please provide your encrypted code: ')

try:
    encrypted_code = bytes.fromhex(encrypted_code_hex)
except:
    print('Invalid hex encoding. Goodbye')
    sys.exit(1)

valid_signature, encrypted_code = validate_ciphertext(encrypted_code)
if not valid_signature:
    print('Eyy, what is this crap?! This code has not been properly vetted by my henchmen.')
    print('Talk to them to get this code validated. Do you think I will just run any untrusted code? Think again loser.')
    sys.exit(1)

print('')
key_hex = input('Very well. Now hand me the me the hex encoded key to decrypt this code: ')
try:
    key = bytes.fromhex(key_hex)
except:
    print('Invalid hex encoding. Goodbye')
    sys.exit(1)

try:
    code = decrypt_code(encrypted_code, key)
except:
    print('Failed to decrypt code. Key or ciphertext invalid')
    sys.exit(1)

print('')
print('Ok, I will now try to run the code.')
status, message = run_emulator(code, can_touch_secret=True)
if status:
    print('')
    print('The code does seem to do what it is spposed to. It copied the message to the destination.')
    print('Good job! I will contact you in the future for further assignments.')
else:
    print('Your program does not seem to do what it is supposed to do.')
    print('This was the result: %s' % message)
    print('Do not try any trickeries on me again or you will regret it!')

print('')
print('Now get out!')
