# Builds the player handout crystal-ball (the key check is computed by C++
# templates at compile time) with the author's Makefile.
FROM debian:trixie-slim
RUN apt-get update && apt-get install -y --no-install-recommends clang make && rm -rf /var/lib/apt/lists/*
WORKDIR /build
COPY Makefile crystal-ball.cpp keygen.hpp ./
RUN make crystal-ball
