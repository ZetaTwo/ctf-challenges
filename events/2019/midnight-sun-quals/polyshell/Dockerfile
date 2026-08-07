FROM ubuntu:latest
ENV DEBIAN_FRONTEND noninteractive

RUN apt-get update && apt-get update --fix-missing && apt-get -y upgrade
RUN apt-get install -y python3 python3-pip
RUN pip3 install unicorn

ADD 1000words.txt server.py /app/
WORKDIR /app

CMD ["/usr/bin/env", "python3", "server.py", "0.0.0.0", "30000"]
