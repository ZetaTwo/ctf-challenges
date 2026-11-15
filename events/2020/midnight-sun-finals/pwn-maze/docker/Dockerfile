FROM ubuntu:20.04
ENV DEBIAN_FRONTEND noninteractive

RUN apt-get update && apt-get install -y apt-transport-https
RUN apt-get install -y xinetd

RUN groupadd -r ctf && useradd -r -g ctf ctf
ADD docker/ctf.xinetd /etc/xinetd.d/ctf
ADD docker/files/ /home/ctf/
ADD flag.txt /home/ctf/
# The compiled binary is gitignored; use the one shipped in the handout.
ADD maze.tgz /tmp/handout/
RUN cp /tmp/handout/dist/maze /home/ctf/chall && rm -rf /tmp/handout

RUN chmod 440 /home/ctf/*
RUN chown -R root:ctf /home/ctf
RUN chmod 750 /home/ctf/redir.sh
RUN chmod 750 /home/ctf/chall

CMD ["/usr/sbin/xinetd", "-dontfork"]
