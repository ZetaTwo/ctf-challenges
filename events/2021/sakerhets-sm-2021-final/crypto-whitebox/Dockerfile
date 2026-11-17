# Builds the player handout: generate-and-test.py bakes the AES key into the
# whitebox encryptor.py, checks it against a reference AES, and encrypts the
# flag to secret-message.txt.
FROM python:3.12-slim
RUN pip install --no-cache-dir aeskeyschedule pycryptodome
WORKDIR /build
COPY aes_whitebox_template.py generate-and-test.py ./
RUN python3 generate-and-test.py
