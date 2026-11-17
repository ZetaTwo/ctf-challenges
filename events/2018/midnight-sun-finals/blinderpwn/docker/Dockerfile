# Builds src/blinderpwn.c (32-bit PIE, src/Makefile) with i386/ubuntu:18.04's
# toolchain and serves it under nsjail against that image's own i386 glibc
# 2.27. The binary and that libc are the player handout (/dist in the chroot),
# so the solver resolves its ret2libc from exactly the deployed libc.
# Built from the challenge root for src/.
FROM i386/ubuntu:18.04 AS build
RUN apt-get update && apt-get install -y --no-install-recommends gcc libc6-dev make && rm -rf /var/lib/apt/lists/*
COPY src/Makefile src/blinderpwn.c /build/
RUN make -C /build blinderpwn

FROM i386/ubuntu:18.04 AS chroot

RUN groupadd -g 1337 ctf && useradd -r -u 1337 -g ctf ctf
RUN mkdir -p /home/ctf
COPY --from=build /build/blinderpwn /home/ctf/chall
COPY docker/flag /home/ctf/flag
RUN chmod 755 /home/ctf/chall && chown root:ctf /home/ctf/flag && chmod 440 /home/ctf/flag
RUN mkdir /dist && cp /home/ctf/chall /dist/chall && cp -L /lib/i386-linux-gnu/libc.so.6 /dist/libc.so.6

FROM ghcr.io/google/nsjail/nsjail:latest

ARG DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y netcat-traditional && rm -rf /var/lib/apt/lists/*

COPY --from=chroot / /chroot

ENTRYPOINT ["nsjail", "--port", "31337", "--chroot", "/chroot/", \
            "--user", "1337", "--group", "1337", "--cwd", "/home/ctf/", \
            "--tmpfsmount", "/tmp", "/home/ctf/chall"]

HEALTHCHECK --start-period=20s --start-interval=1s CMD nc -zv 127.0.0.1 31337 || exit 1
