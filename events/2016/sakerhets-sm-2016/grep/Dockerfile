# Generates the player handout (a 1M-line username/password list). The target
# line for user "carlsven" is written by generate.py.
FROM python:3-slim
RUN apt-get update && apt-get install -y --no-install-recommends wamerican && rm -rf /var/lib/apt/lists/*
COPY static/generate.py /generate.py
RUN cd / && python3 /generate.py
