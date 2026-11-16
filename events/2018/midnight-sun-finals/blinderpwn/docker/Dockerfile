# Serves the prebuilt 32-bit PIE `chall` under nsjail against the exact i386
# glibc 2.27 the challenge shipped (src/libc.so.6), so the solver can resolve
# a ret2libc from that same file. i386/ubuntu:18.04 supplies the matching
# loader and a 32-bit /bin/sh for the final shell. Deploy-only change; the
# challenge binary is unchanged. Built from the challenge root for src/.
FROM i386/ubuntu:18.04 AS chroot

RUN groupadd -g 1337 ctf && useradd -r -u 1337 -g ctf ctf
RUN mkdir -p /home/ctf
COPY docker/chall /home/ctf/chall
COPY docker/flag /home/ctf/flag
COPY src/libc.so.6 /lib/i386-linux-gnu/libc.so.6
RUN chmod 755 /home/ctf/chall && chown root:ctf /home/ctf/flag && chmod 440 /home/ctf/flag

FROM ghcr.io/google/nsjail/nsjail:latest

ARG DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y netcat-traditional && rm -rf /var/lib/apt/lists/*

COPY --from=chroot / /chroot

ENTRYPOINT ["nsjail", "--port", "31337", "--chroot", "/chroot/", \
            "--user", "1337", "--group", "1337", "--cwd", "/home/ctf/", \
            "--tmpfsmount", "/tmp", "/home/ctf/chall"]

HEALTHCHECK --start-period=20s --start-interval=1s CMD nc -zv 127.0.0.1 31337 || exit 1
