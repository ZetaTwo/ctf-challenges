# Builds the player handout: the Makefile builds the encryptor, which emits
# the encrypted flag as flag.c, then compiles and strips flag-generator.
FROM debian:trixie-slim
RUN apt-get update && apt-get install -y --no-install-recommends gcc libc6-dev make && rm -rf /var/lib/apt/lists/*
WORKDIR /build
COPY Makefile challenge.c encryptor.c fib.c fib.h fib-ref.c fib-ref.h flag.h ./
RUN make flag-generator
