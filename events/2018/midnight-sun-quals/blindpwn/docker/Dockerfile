# Serves the prebuilt 32-bit static `chall` under nsjail. The original xinetd
# setup referenced a challservice binary that isn't in the repo; this is a
# deploy-only change and keeps the exact binary the ROP chain targets.
FROM ubuntu:24.04 AS chroot

RUN groupadd -g 1337 ctf && useradd -r -u 1337 -g ctf ctf
RUN mkdir -p /home/ctf
COPY chall /home/ctf/chall
COPY flag /home/ctf/flag
RUN chmod 755 /home/ctf/chall && chown root:ctf /home/ctf/flag && chmod 440 /home/ctf/flag

FROM ghcr.io/google/nsjail/nsjail:latest

ARG DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y netcat-traditional && rm -rf /var/lib/apt/lists/*

COPY --from=chroot / /chroot

ENTRYPOINT ["nsjail", "--port", "31337", "--chroot", "/chroot/", \
            "--user", "1337", "--group", "1337", "--cwd", "/home/ctf/", \
            "--tmpfsmount", "/tmp", "/home/ctf/chall"]

HEALTHCHECK --start-period=20s --start-interval=1s CMD nc -zv 127.0.0.1 31337 || exit 1
