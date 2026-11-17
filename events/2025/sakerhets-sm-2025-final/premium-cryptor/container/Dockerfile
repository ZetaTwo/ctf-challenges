# Build context is the challenge root. Build stage: the author's Makefile
# (gcc -s -O1) turns challenge.c into container/chall.
FROM debian:bookworm-slim AS build
RUN apt-get update && apt-get install -y --no-install-recommends gcc libc6-dev make && rm -rf /var/lib/apt/lists/*
WORKDIR /build
COPY Makefile challenge.c ./
RUN mkdir container && make container/chall

FROM debian:bookworm-slim AS chroot

ARG DEBIAN_FRONTEND="noninteractive"

RUN groupadd -g 1337 ctf && useradd -r -u 1337 -g ctf ctf
RUN mkdir -p /home/ctf/

COPY --from=build /build/container/chall /home/ctf/
COPY container/flag.txt /home/ctf/

# Now setting up the actual container
FROM ghcr.io/google/nsjail/nsjail:latest

COPY --from=chroot / /chroot

ENTRYPOINT nsjail --port 1337 --chroot /chroot/ --user 1337 --group 1337 --cwd /home/ctf/ --tmpfsmount /tmp --bindmount_ro /etc/resolv.conf:/etc/resolv.conf /home/ctf/chall
