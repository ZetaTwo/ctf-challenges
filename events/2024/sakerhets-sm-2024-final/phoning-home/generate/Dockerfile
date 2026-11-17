# Rebuilds the player handout (capture.pcap) offline, without the original
# Chrome/compose setup. Build context is the challenge root so it can reuse the
# real c2/malware.py and c2/server.py protocol.
FROM python:3.12-slim
RUN apt-get update && apt-get install -y --no-install-recommends procps && rm -rf /var/lib/apt/lists/*
RUN pip install --no-cache-dir scapy
WORKDIR /gen
COPY c2/malware.py c2/server.py ./
COPY generate/generate.py ./
RUN python3 generate.py /capture.pcap
