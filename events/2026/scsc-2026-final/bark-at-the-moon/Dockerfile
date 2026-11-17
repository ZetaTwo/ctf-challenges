# Builds the player handout with the author's Makefile: luamin minifies
# src/challenge.lua, Lua 5.5.0's luac compiles it to bytecode, and the
# bytecode is embedded (xxd -i) into a clang-built host with liblua linked in.
# The Lua tarball (checksum-pinned) and luamin are fetched here up front;
# the Makefile's own fetch steps would use pnpm and lack a rule to unpack.
# (The Makefile pipes the source to `luamin -c`: with `--file`, luamin reads
# stdin first whenever it is not a TTY, so it failed outside a terminal.)
FROM debian:trixie-slim
RUN apt-get update && apt-get install -y --no-install-recommends ca-certificates curl make clang gcc libc6-dev xxd nodejs npm && rm -rf /var/lib/apt/lists/*
WORKDIR /build
ARG LUA_SHA256=57ccc32bbbd005cab75bcc52444052535af691789dba2b9016d5c50640d68b3d
RUN curl -fsSLO https://www.lua.org/ftp/lua-5.5.0.tar.gz \
 && echo "$LUA_SHA256  lua-5.5.0.tar.gz" | sha256sum -c - \
 && tar zxf lua-5.5.0.tar.gz
RUN npm install --no-fund --no-audit luamin@1.0.4
COPY Makefile ./
COPY src/ src/
RUN make challenge
