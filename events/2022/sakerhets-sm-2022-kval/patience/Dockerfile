# Builds the player handout: the Makefile assembles frames/ into a GIF with
# ImageMagick and adjust-timings.py stretches the frame delays.
FROM python:3.12-slim
RUN apt-get update && apt-get install -y --no-install-recommends imagemagick make && rm -rf /var/lib/apt/lists/*
WORKDIR /build
COPY Makefile adjust-timings.py ./
COPY frames/ frames/
RUN make patience.gif
