# Builds the player handout with the author's build.sh: the Kaitai Struct
# compiler (ksc, checksum-pinned release) generates the snes9x savestate
# parser, build_challenge.py blanks the CPU block of src/MarioPaint.001 into
# dist/masterpiece.000, and build.sh tars dist/.
FROM python:3.12-slim
RUN apt-get update && apt-get install -y --no-install-recommends ca-certificates curl default-jre-headless && rm -rf /var/lib/apt/lists/*
ARG KSC=0.11
ARG KSC_SHA256=28d6b6ec917e394ed41cb6f62169a8f6b584d9a5242cbe0785b0568d95e032ea
RUN curl -fsSLo /tmp/ksc.deb https://github.com/kaitai-io/kaitai_struct_compiler/releases/download/$KSC/kaitai-struct-compiler_${KSC}_all.deb \
 && echo "$KSC_SHA256  /tmp/ksc.deb" | sha256sum -c - \
 && apt-get update && apt-get install -y --no-install-recommends /tmp/ksc.deb && rm -rf /tmp/ksc.deb /var/lib/apt/lists/*
RUN pip install --no-cache-dir kaitaistruct
WORKDIR /build
COPY build.sh build_challenge.py snes9x_savestate.ksy ./
COPY src/MarioPaint.001 src/
RUN sed 's/python3.8 /python3 /' build.sh | sh
