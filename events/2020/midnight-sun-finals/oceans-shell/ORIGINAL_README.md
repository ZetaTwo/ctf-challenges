
Inspiration: https://keymaterial.net/2020/09/07/invisible-salamanders-in-aes-gcm-siv/


Two services: protector, runner

submit AES-GCM-SIV encrypted shellcode and key
protector decrypts, runs and checks that it (performs specfic task and) doesn't access /flag, if ok, signs the ciphertext (but not key)
runner accepts signed ciphertext + key, first checks signature, if ok, decrypts with key and runs, output returned
