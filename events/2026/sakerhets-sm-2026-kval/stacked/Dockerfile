# Builds the player handout: generate.py (seeded) emits the stack program as
# program.{c,h}, then the Makefile compiles and strips challenge.
FROM debian:trixie-slim
RUN apt-get update && apt-get install -y --no-install-recommends clang make python3 && rm -rf /var/lib/apt/lists/*
WORKDIR /build
COPY Makefile challenge.c generate.py ./
RUN make challenge
