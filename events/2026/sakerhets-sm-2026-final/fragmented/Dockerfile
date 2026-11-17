# Builds the player handout with the author's Makefile: clang compiles each
# module to wasm32, wasmtime precompiles it to .cwasm, and cargo (nightly,
# build-std) embeds them into build/fragmented. Toolchains are pinned to what
# built the original: rustc 1.95.0-nightly (efc9e1b50 2026-02-06) and
# wasmtime 41.0.3 (a .cwasm only loads in the exact wasmtime that made it).
FROM debian:trixie-slim
RUN apt-get update && apt-get install -y --no-install-recommends ca-certificates curl xz-utils make gcc libc6-dev clang lld && rm -rf /var/lib/apt/lists/*
ARG RUST_TOOLCHAIN=nightly-2026-02-07
ENV RUSTUP_HOME=/opt/rustup CARGO_HOME=/opt/cargo PATH=/opt/cargo/bin:$PATH
RUN curl -fsSL https://sh.rustup.rs | sh -s -- -y --profile minimal --default-toolchain $RUST_TOOLCHAIN --component rust-src
ARG WASMTIME=41.0.3
ARG WASMTIME_SHA256=797d0a4f790e79c33ccaf43bfe413f077fff951e3a35145afe7b5a8324f14644
RUN curl -fsSLo /tmp/wasmtime.tar.xz https://github.com/bytecodealliance/wasmtime/releases/download/v$WASMTIME/wasmtime-v$WASMTIME-x86_64-linux.tar.xz \
 && echo "$WASMTIME_SHA256  /tmp/wasmtime.tar.xz" | sha256sum -c - \
 && tar -C /usr/local/bin --strip-components=1 -xJf /tmp/wasmtime.tar.xz wasmtime-v$WASMTIME-x86_64-linux/wasmtime && rm /tmp/wasmtime.tar.xz
WORKDIR /build
COPY Makefile Cargo.toml Cargo.lock ./
COPY .cargo/ .cargo/
COPY src/ src/
COPY modules/ modules/
RUN make build/fragmented
