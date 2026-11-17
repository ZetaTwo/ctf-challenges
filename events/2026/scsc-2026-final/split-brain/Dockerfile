# Builds the player handout with the author's Makefile: assembler.py turns the
# flag checker into programs/flag_checker.bin and cargo (nightly, build-std)
# embeds it into build/split-brain. The toolchain is pinned to what built the
# original: rustc 1.95.0-nightly (e96bb7e44 2026-01-27).
FROM debian:trixie-slim
RUN apt-get update && apt-get install -y --no-install-recommends ca-certificates curl make gcc libc6-dev python3 && rm -rf /var/lib/apt/lists/*
ARG RUST_TOOLCHAIN=nightly-2026-01-28
ENV RUSTUP_HOME=/opt/rustup CARGO_HOME=/opt/cargo PATH=/opt/cargo/bin:$PATH
RUN curl -fsSL https://sh.rustup.rs | sh -s -- -y --profile minimal --default-toolchain $RUST_TOOLCHAIN --component rust-src
WORKDIR /build
COPY Makefile Cargo.toml Cargo.lock assembler.py ./
COPY .cargo/ .cargo/
COPY src/ src/
COPY programs/ programs/
RUN make build/split-brain
