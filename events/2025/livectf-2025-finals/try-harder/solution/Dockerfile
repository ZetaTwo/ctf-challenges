# CI solver image: solve.py counts executed blocks under qemu-user.
FROM python:3.12-slim-trixie

RUN apt-get update \
 && apt-get install -y --no-install-recommends qemu-user \
 && rm -rf /var/lib/apt/lists/*
RUN pip install --no-cache-dir pwntools

ENV PWNLIB_NOTERM=1 PYTHONUNBUFFERED=1
