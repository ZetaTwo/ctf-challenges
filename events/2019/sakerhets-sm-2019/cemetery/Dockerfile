# Builds the player handout: build.sh generates the flag checker, obfuscates
# its assembly, links and strips cemetery, and checks it accepts the flag.
FROM debian:trixie-slim
RUN apt-get update && apt-get install -y --no-install-recommends gcc libc6-dev python3 && rm -rf /var/lib/apt/lists/*
WORKDIR /build
COPY challenge.c generate-flag.py obfuscate.py build.sh ./
RUN chmod +x generate-flag.py obfuscate.py && sh build.sh
