# Builds the player handout: secret/generate.sh appends a zip of the flag to
# original.png, giving the PNG/ZIP polyglot static/mora.png.
FROM debian:trixie-slim
RUN apt-get update && apt-get install -y --no-install-recommends zip && rm -rf /var/lib/apt/lists/*
COPY secret/ /build/secret/
RUN mkdir /build/static && cd /build/secret && sh generate.sh
