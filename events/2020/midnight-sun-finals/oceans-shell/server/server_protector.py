#!/usr/bin/env python3

import sys
if sys.version_info.major < 3:
    print('ERROR: This challenge should be run in Python 3')
    sys.exit(1)

from server_common import decrypt_code, run_emulator, sign_ciphertext
from emulator import MESSAGE_ADDRESS, OUT_ADDRESS, SECRET_ADDRESS

print('Hello and welcome!')
print('I will verify your program and sign it before you are allowed to submit it to the boss')
print('Your program should be submitted in the form of x86-64 shellcode encrypted with AES-GCM-SIV and hex encoded')
print('Your program should take the null-terminated message stored at address %#10x and copy it to the output address %#10x' % (MESSAGE_ADDRESS, OUT_ADDRESS))
print('')
print('You must under no circumstances touch the secrets stored at address %#10x. They are off limits.' % SECRET_ADDRESS)
print('Even if you could touch the secret it is protected with state of the art RC4 encryption which is beyond your understanding.')
print('We are so confident in this that the first 16 bytes of the secret is actually the key, not that you need to bother but still.')
print('')
encrypted_code_hex = input('Please provide your encrypted code: ')

try:
    encrypted_code = bytes.fromhex(encrypted_code_hex)
except:
    print('Invalid hex encoding. Goodbye')
    sys.exit(1)

print('')
key_hex = input('Thank you. Now please give me the hex encoded key to decrypt this code (I promise I will keep it safe): ')
try:
    key = bytes.fromhex(key_hex)
except:
    print('Invalid hex encoding. Goodbye')
    sys.exit(1)

try:
    code = decrypt_code(encrypted_code, key)
    #code = encrypted_code
except:
    print('Failed to decrypt code. Key or ciphertext invalid')
    sys.exit(1)

print('')
print('Ok, I will now try to run the code.')
status, message = run_emulator(code, can_touch_secret=False)
if status:
    print('')
    print('The code does seem to do what it is spposed to. It copied the message to the destination.')
    print('I will sign this as valid. Here is the signed ciphertext. You may now give this to the boss for execution.')
    
    signed_ciphertext = sign_ciphertext(encrypted_code)

    print('Signed ciphertext: %s' % signed_ciphertext.hex())
else:
    print('Your program does not seem to do what it is supposed to do.')
    print('This was the result: %s' % message)
    print('Do not try any trickeries on me again or you will regret it!')

print('')
print('Now get out!')
