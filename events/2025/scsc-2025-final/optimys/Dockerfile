# Builds the player handout: generate.py (seeded) emits the SPN parameters,
# the Makefile compiles challenge (AVX2; the original used -march=native, now
# pinned to x86-64-v3 to match its instruction set) and encrypts flag.txt into
# flag.enc with it.
FROM debian:trixie-slim
RUN apt-get update && apt-get install -y --no-install-recommends clang make python3 && rm -rf /var/lib/apt/lists/*
WORKDIR /build
COPY Makefile challenge.cpp parameters.hpp generate.py flag.txt ./
RUN make flag.enc
