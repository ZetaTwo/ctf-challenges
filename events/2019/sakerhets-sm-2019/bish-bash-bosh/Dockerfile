# Builds the player handout: build.sh hashes the flag into flag.h, compiles
# and strips bishbashbosh, and sanity-checks it against the flag (its last
# step runs it on a wrong flag, which exits non-zero by design).
FROM debian:trixie-slim
RUN apt-get update && apt-get install -y --no-install-recommends gcc libc6-dev && rm -rf /var/lib/apt/lists/*
WORKDIR /build
COPY bishbashbosh.c build.sh ./
RUN sh build.sh; test -x bishbashbosh
