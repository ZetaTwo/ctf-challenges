# Shared solver base for challenges without their own solver image.
FROM python:3.12-slim-trixie

RUN apt-get update \
 && apt-get install -y --no-install-recommends \
      gcc libc6-dev libffi-dev libgmp-dev libmpfr-dev libmpc-dev socat netcat-openbsd gdb binutils file curl xxd \
 && rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir \
      pwntools requests pycryptodome ecdsa z3-solver gmpy2 scapy arc4 keystone-engine unicorn capstone

ENV PWNLIB_NOTERM=1 PYTHONUNBUFFERED=1
WORKDIR /work
