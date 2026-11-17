# Builds the player handout witch_king_of_angmar with the author's Makefile
# (generate.py needs pycryptodome for the RC4-encrypted target).
FROM python:3.12-slim-trixie
RUN apt-get update && apt-get install -y --no-install-recommends gcc libc6-dev make && rm -rf /var/lib/apt/lists/*
RUN pip install --no-cache-dir pycryptodome
WORKDIR /build
COPY Makefile witch_king_of_angmar.c generate.py ./
RUN make
