# Builds the player handout with the author's Makefile: zig build
# -Drelease-small (Zig 0.9.x; the original binary was linked by Zig 0.9's
# LLD 13), then strip.
FROM debian:trixie-slim
RUN apt-get update && apt-get install -y --no-install-recommends ca-certificates curl xz-utils make binutils && rm -rf /var/lib/apt/lists/*
ARG ZIG=0.9.1
ARG ZIG_SHA256=be8da632c1d3273f766b69244d80669fe4f5e27798654681d77c992f17c237d7
RUN curl -fsSLo /tmp/zig.tar.xz https://ziglang.org/download/$ZIG/zig-linux-x86_64-$ZIG.tar.xz \
 && echo "$ZIG_SHA256  /tmp/zig.tar.xz" | sha256sum -c - \
 && mkdir /opt/zig && tar -C /opt/zig --strip-components=1 -xJf /tmp/zig.tar.xz && rm /tmp/zig.tar.xz
ENV PATH=/opt/zig:$PATH
WORKDIR /build
COPY Makefile build.zig ./
COPY src/ src/
RUN make recursive
