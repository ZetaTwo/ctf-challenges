# Builds the player handout saruman with the author's Makefile.
FROM debian:trixie-slim
RUN apt-get update && apt-get install -y --no-install-recommends gcc libc6-dev make python3 && rm -rf /var/lib/apt/lists/*
WORKDIR /build
COPY Makefile saruman.c generate.py ./
RUN make
