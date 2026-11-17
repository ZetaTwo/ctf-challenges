# Build stage: the author's build.sh (32-bit, against i386 hunspell), plus the
# player handout essay.tar.gz (binary + install.sh) as package.sh made it.
FROM ubuntu:24.04 AS build
ENV DEBIAN_FRONTEND noninteractive
RUN dpkg --add-architecture i386 && apt-get update \
 && apt-get install -y --no-install-recommends g++-multilib libhunspell-dev:i386 pkg-config \
 && rm -rf /var/lib/apt/lists/*
WORKDIR /build
COPY essay.cpp build.sh install.sh package.sh ./
RUN PKG_CONFIG_PATH=/usr/lib/i386-linux-gnu/pkgconfig sh build.sh && sh package.sh

FROM ubuntu:24.04

ENV DEBIAN_FRONTEND noninteractive

RUN dpkg --add-architecture i386
RUN apt-get update --fix-missing && apt-get -y upgrade
RUN apt-get install -y xinetd libc6:i386 libhunspell-1.7-0:i386 hunspell-en-us

RUN groupadd -r ctf && useradd -r -g ctf ctf

#add chall items
ADD docker/ctf.xinetd /etc/xinetd.d/ctf
ADD docker/chall_init.sh /etc/chall_init.sh
ADD docker/redir.sh /home/ctf/redir.sh
ADD flag.txt /home/ctf/flag.txt
COPY --from=build /build/essay /home/ctf/chall
COPY --from=build /build/essay.tar.gz /essay.tar.gz

#set some proper permissions
RUN chown -R root:ctf /home/ctf
RUN chmod 750 /home/ctf/chall
RUN chmod 750 /home/ctf/redir.sh
RUN chmod 440 /home/ctf/flag.txt
RUN chmod 700 /etc/chall_init.sh

CMD /etc/chall_init.sh
