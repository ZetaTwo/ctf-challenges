#!/usr/bin/env python3

from ecdsa.util import PRNG
from ecdsa import SigningKey
from time import time

FLAG = 'midnight{number_used_once_or_twice_or_more_e8595d72819c03bf07e534a9adf71e8a}'
FLAG_COMMAND = 'please_give_me_the_flag'

def sign_message(key, message):
    rng = PRNG(int(time()))
    return key.sign(message, entropy=rng)


def generate_key():
    return SigningKey.generate()


def verify_message(key, signature, message):
    try:
        is_ok = key.verifying_key.verify(signature, message)
    except:
        return False
    return is_ok


def print_welcome():
    print("""
    Hello! Welcome to the message signature service.
    Here you can get messages signed and signatures verified.
    We even have a bug bounty program to prove how secure we are.
    """)


def get_choice(num_choices):
    while True:
        try:
            choice = input('> ').strip()
        except:
            print("Could not get input")
            return False
            
        try:
            choice = int(choice)
            if choice > 0 and choice <= num_choices:
                return choice
            else:
                raise IndexError("Choice not in range [1,%d]" % choice)
        except:
            print('Invalid choice. Please choose an option between 1 and %d.' % num_choices)


def menu():
    print("""
    1. Sign message
    2. Verify signature
    3. Get flag
    4. Exit
    """)
    return get_choice(4)
    
def menu_sign_message(key):
    print("""
    Please input a message that you want to be signed.
    """)
    try:
        message = input('message> ').strip()
    except:
        print("Failed to get input")
        return False
    if message == FLAG_COMMAND:
        print("You are not allowed to sign that. That would be too easy!")
        return False
    signature = sign_message(key, message.encode('utf-8'))
    print('Signature: %s' % signature.hex())
    return True


def menu_verify_signature(key):
    print("""
    Please input a message and a corresponding signature to check if it is valid.
    """)
    try:
        message = input('message> ').strip().encode('utf-8')
        signature = input('signature> ').strip()
    except:
        print("Failed to get input")
        return False
    try:
        signature = bytes.fromhex(signature)
    except:
        print("Invalid hex data in signature")
        return True
    is_ok = verify_message(key, signature, message)
    if is_ok:
        print("Signature valid")
    else:
        print("Signature invalid!")
    return True

def menu_get_flag(key):
    print("""
    Welcome to the bug bounty program for this service.
    No one will ever be able to forge a valid signature.
    To prove this, if you can manage to provide a valid signature for the message "%s" I will give you a treat.
    """ % FLAG_COMMAND)
    try:
        signature = input('signature> ').strip()
    except:
        print("Failed to get input")
        return False
    try:
        signature = bytes.fromhex(signature)
    except:
        print("Invalid hex data in signature")
        return True
    
    is_ok = verify_message(key, signature, FLAG_COMMAND.encode('utf-8'))
    if is_ok:
        print("Signature valid: %s" % FLAG)
        return False
    else:
        print("Invalid signature. Intruder alert!")
        return False
    return True

key = generate_key()
#print(key.curve.order)
print_welcome()
while True:
    choice = menu()
    if not choice or choice == 4:
        print("Goodbye!")
        break
    elif choice == 1:
        result = menu_sign_message(key)
    elif choice == 2:
        result = menu_verify_signature(key)
    elif choice == 3:
        result = menu_get_flag(key)
    else:
        raise IndexError("Invalid choice %d" % choice)

    if not result:
        break
