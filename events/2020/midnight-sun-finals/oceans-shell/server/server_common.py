from emulator import emulate_code
from reference import AES_GCM_SIV
import hmac

MESSAGE = 'Hello my friend, how are you?'
FLAG = 'midnight{smh_bitten_by_salamanders_in_my_siv}'

# print(int.to_bytes(secrets.randbits(64), 64//8, 'little').hex())
RC4_KEY = b'85ea64081c5795a2'

# print(int.to_bytes(secrets.randbits(256), 256//8, 'little').hex())
HMAC_KEY = '17157f03532ec791f6eeb79e8b221566d22bb3a55c5f937d5390ed05d7155250'


def validate_ciphertext(ciphertext):
    digester = hmac.new(bytes.fromhex(HMAC_KEY), digestmod='sha256')
    ciphertext, target = ciphertext[:-digester.digest_size], ciphertext[-digester.digest_size:] 
    digester.update(ciphertext)
    digest = digester.digest()
    return hmac.compare_digest(target, digest), ciphertext


def sign_ciphertext(ciphertext):
    digester = hmac.new(bytes.fromhex(HMAC_KEY), digestmod='sha256')
    digester.update(ciphertext)
    return ciphertext + digester.digest()


def decrypt_code(ciphertext, key):
    nonce, ciphertext = ciphertext[:12], ciphertext[12:]
    aes = AES_GCM_SIV(key, nonce)
    return aes.decrypt(ciphertext, b'')


def run_emulator(code, can_touch_secret=False):
    success, out_message = emulate_code(code, MESSAGE.encode('ascii'), FLAG.encode('ascii'), RC4_KEY, can_touch_secret=can_touch_secret)
    if success:
        if all(x < 127 for x in out_message):
            result_message = out_message.decode('ascii').rstrip('\0')
            return result_message == MESSAGE, result_message
        else:
            return False, "Hmm, the message doesn't seem printable, something must have gone wrong"
    else:
        return False, out_message
