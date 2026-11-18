# Builds the player handout dist.tgz (obfuscated malware.pyc) under Python 3.7,
# the version build.py's marshal.dumps targeted — build.py emits the unpacker
# with the RC4-encrypted payload, obfuscator.py rewrites it to bytecode.
FROM python:3.7-slim
WORKDIR /build
COPY build.py obfuscator.py ./
RUN python3 build.py > challenge.py \
 && python3 obfuscator.py challenge.py \
 && mkdir -p dist && mv challenge.obf.pyc dist/malware.pyc \
 && tar -C dist -czf /build/dist.tgz malware.pyc
