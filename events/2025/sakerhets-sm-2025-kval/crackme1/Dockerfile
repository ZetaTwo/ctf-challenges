# Builds the player handout: src/generate.py splits the flag under random
# keys into src/flag.{c,h}, then the Makefile compiles crackme1.
FROM debian:trixie-slim
RUN apt-get update && apt-get install -y --no-install-recommends gcc libc6-dev make python3 && rm -rf /var/lib/apt/lists/*
WORKDIR /build
COPY Makefile ./
COPY src/crackme.c src/generate.py src/
RUN make crackme1
