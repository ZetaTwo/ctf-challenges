FROM ubuntu:20.04
ENV DEBIAN_FRONTEND noninteractive

RUN apt-get update && apt-get install -y apt-transport-https
RUN apt-get install -y xinetd python3 python3-pip

RUN groupadd -r ctf && useradd -r -g ctf ctf
ADD docker/ctf.xinetd /etc/xinetd.d/ctf
ADD docker/files/ /home/ctf/
ADD server/emulator.py /home/ctf/
ADD server/reference.py /home/ctf/
ADD server/server_common.py /home/ctf/
ADD server/server_protector.py /home/ctf/server.py
ADD server/requirements.txt /home/ctf/

RUN pip3 install -r /home/ctf/requirements.txt

RUN chmod 440 /home/ctf/*
RUN chown -R root:ctf /home/ctf
RUN chmod 750 /home/ctf/redir.sh
RUN chmod 750 /home/ctf/

CMD ["/usr/sbin/xinetd", "-dontfork"]
