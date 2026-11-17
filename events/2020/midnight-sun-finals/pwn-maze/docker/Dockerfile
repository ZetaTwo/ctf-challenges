# Build stage: build.sh's compile + strip steps (its docker-compose/extract
# steps are what this Dockerfile does below).
FROM ubuntu:20.04 AS build
RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends gcc libc6-dev binutils && rm -rf /var/lib/apt/lists/*
WORKDIR /build
COPY config.h maze-generator.c maze-generator.h maze-node.c maze-node.h program.c seccomp.h util.c util.h ./
RUN gcc -O2 -o maze program.c maze-node.c util.c maze-generator.c -Wall -Wpedantic -U_FORTIFY_SOURCE -D_FORTIFY_SOURCE=0 \
 && strip maze

FROM ubuntu:20.04
ENV DEBIAN_FRONTEND noninteractive

RUN apt-get update && apt-get install -y apt-transport-https
RUN apt-get install -y xinetd

RUN groupadd -r ctf && useradd -r -g ctf ctf
ADD docker/ctf.xinetd /etc/xinetd.d/ctf
ADD docker/files/ /home/ctf/
ADD flag.txt /home/ctf/
COPY --from=build /build/maze /home/ctf/chall
# Player handout maze.tgz: the binary and the deployed libc, as build.sh made it.
RUN mkdir -p /tmp/handout/dist && cp /home/ctf/chall /tmp/handout/dist/maze \
 && cp -L /lib/x86_64-linux-gnu/libc.so.6 /tmp/handout/dist/libc.so.6 \
 && tar -C /tmp/handout -czf /maze.tgz dist && rm -rf /tmp/handout

RUN chmod 440 /home/ctf/*
RUN chown -R root:ctf /home/ctf
RUN chmod 750 /home/ctf/redir.sh
RUN chmod 750 /home/ctf/chall

CMD ["/usr/sbin/xinetd", "-dontfork"]
