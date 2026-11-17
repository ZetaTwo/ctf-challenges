# Builds the player handout: build.py zeroes the IHDR dimensions of
# original.png (fixing up the CRC) to produce mosad.png.
FROM python:3.12-slim
WORKDIR /build
COPY build.py original.png ./
RUN python3 build.py
