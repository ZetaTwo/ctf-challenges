# Builds the player handout: generate.py hides an input()-hooking zip payload
# (random XOR key) inside tricky.py.
FROM python:3.12-slim
RUN apt-get update && apt-get install -y --no-install-recommends make && rm -rf /var/lib/apt/lists/*
WORKDIR /build
COPY Makefile generate.py ./
RUN make tricky.py
