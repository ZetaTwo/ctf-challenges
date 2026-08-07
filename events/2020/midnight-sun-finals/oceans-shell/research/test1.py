from reference import AES_GCM_SIV



key1 = bytes.fromhex('d3b5d9d2954c7eb11e40ee852a1f774c')
key2 = bytes.fromhex('df4a053cde75dfccb7b774706e3102c5')
#nonce = bytes.fromhex('0d4c66050de9c49163327992')
ciphertext = bytes.fromhex('47328634d4155733b81694548a44b8d92312973a702a8ef9c7165bb6cecdf1b585c5706324a7284ea6a6574cecb783e2924f7571a2bd2542701ac8b0906bdc2116dfcbf506ee97aabc553be634be4fe4432d89f5d7f24e305a0fcaaeeca8a3e0749dc1389097ceae0f5dfa9e3594a8ab72497eb71e8f58df9626f848f133332b3e3ab51aeecfdc8f50fba9192577a96ea0332f17dfaf121caf763c08510e1ae3d0aaad101b5f42478b593724b6d851e7e131b559c359580a0a1dcbec')
nonce, ciphertext = ciphertext[:12], ciphertext[12:]

aes = AES_GCM_SIV(key1, nonce)
m1 = aes.decrypt(ciphertext, b'')
print(m1)

aes = AES_GCM_SIV(key2, nonce)
m2 = aes.decrypt(ciphertext, b'')
print(m2)
