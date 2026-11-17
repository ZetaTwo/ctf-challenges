# Generates the player handout like build.sh: hides message.txt in the IP
# evil bits of input.pcap and ships the result as drevil.tgz.
FROM python:3-slim
RUN pip install --no-cache-dir scapy
COPY src/ /src/
RUN cd /src && python3 process.py && mv output.pcap dr-evil.pcap && tar czf /drevil.tgz dr-evil.pcap
