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
ADD essay /home/ctf/chall

#set some proper permissions
RUN chown -R root:ctf /home/ctf
RUN chmod 750 /home/ctf/chall
RUN chmod 750 /home/ctf/redir.sh
RUN chmod 440 /home/ctf/flag.txt
RUN chmod 700 /etc/chall_init.sh

CMD /etc/chall_init.sh
