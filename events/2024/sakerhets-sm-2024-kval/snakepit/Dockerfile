# Builds the player handout: generate.py nests one zlib/base64/XOR layer per
# flag character (random keys) into challenge.py.
FROM python:3.12-slim
WORKDIR /build
COPY generate.py build.sh ./
RUN sh build.sh >/dev/null
