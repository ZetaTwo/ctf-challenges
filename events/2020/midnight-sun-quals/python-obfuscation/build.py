#!/usr/bin/env python3

import marshal
import hashlib
import base64
import sys

def payload():
    print("TODO: Implement interface with PLC")
    print("TODO: Implement CnC communications")
    print("TODO: Implement misattribution bait")
    print("TODO: Implement payload to destroy PLC")
    
    print("Alert! Your power plant has been hacked and will self-destruct within 2 hours")
    print("To cancel the self-destruct sequence, please input the override code")
    code = input('Override code: ').strip()
    code = base64.b64encode(bytes(x^0x42 for x in code.encode('ascii'))).decode('ascii')
    if code == 'LysmLCslKjY5Oy03HS9zJSp1HTUjLDYdNnIdISpxISkdJiM2HSZxIS0vMisuIzYrciw/':
        print("TODO: Implement override function... sorry.")
    else:
        print("Invalid code. Override function disabled. Reactor meltdown imminent.")

UNPACKER = """
#!/usr/bin/env python3

import marshal
import types
import base64
import hashlib
import os

PAYLOAD = "%s"

def rc4(data, key):
    res = []
    S = []
    for i in range(256):
        S.append(i)

    j = 0
    for i in range(256):
        j = (j + S[i] + key[i %% len(key)]) %% 256
        S[j], S[i] = S[i], S[j]

    EVIL = 0
    for b in data:
        i = (i + 1) %% 256
        j = (j + S[i]) %% 256
        S[j], S[i] = S[i], S[j]
        K = S[(S[i] + S[j]) %% 256]
        res.append(K ^ b)
    
    return bytes(res)

if __name__ == '__main__':
    x = hashlib.sha256(bytes(0x42^i^x for i,x in enumerate(os.getlogin().encode('ascii')[:6]))).hexdigest().encode('ascii')
    payload_dec = rc4(base64.b64decode(PAYLOAD), x)
    try:
        payload_code = marshal.loads(payload_dec)
        payload_func = types.FunctionType(payload_code, globals(), "payload")
        payload_func()
    except:
        pass
"""

def rc4_fake(data, key):
    res = []
    S = []
    for i in range(256):
        S.append(i)

    j = 0
    for i in range(256):
        j = (j + S[i] + key[i % len(key)]) % 256
        S[j], S[i] = S[i], S[j]

    for b in data:
        i = (i + 1) % 256
        j = (j + S[i]) % 256
        S[j], S[i] = S[i], S[j]
        K = S[(S[i] + S[j]) % 256]
        res.append(K ^ b)

    return bytes(res)

key = hashlib.sha256(bytes(0x42^i^x for i,x in enumerate('plc_42'.encode('ascii')))).hexdigest()
#sys.stderr.write(key + '\n')

payload_string = marshal.dumps(payload.__code__)
payload_encrypted = rc4_fake(payload_string, key.encode('ascii'))
payload_encrypted_b64 = base64.b64encode(payload_encrypted).decode('ascii')
packed = UNPACKER % payload_encrypted_b64
print(packed)
