# Builds the player handout ROM with the author's Makefile: gen_flag.py emits
# the flag tables (include/flag_data.h, enc_flag_data.h, wram_template.h) for
# the Makefile's FLAG/SEQ, then GBDK-2020 4.5.0 (as the original README names,
# checksum-pinned) compiles challenge.gb.
FROM debian:trixie-slim
RUN apt-get update && apt-get install -y --no-install-recommends ca-certificates curl make python3 && rm -rf /var/lib/apt/lists/*
ARG GBDK=4.5.0
ARG GBDK_SHA256=d7857a5f6d135ee4c249043ca26aad9f2ec8ab5d4106d97720d404114f42605c
RUN curl -fsSLo /tmp/gbdk.tar.gz https://github.com/gbdk-2020/gbdk-2020/releases/download/$GBDK/gbdk-linux64.tar.gz \
 && echo "$GBDK_SHA256  /tmp/gbdk.tar.gz" | sha256sum -c - \
 && tar -C /opt -xzf /tmp/gbdk.tar.gz && rm /tmp/gbdk.tar.gz
ENV GBDK_HOME=/opt/gbdk
WORKDIR /build
COPY Makefile gen_flag.py ./
COPY src/ src/
COPY include/checker.h include/common.h include/flag_access.h include/
RUN make gen && make
