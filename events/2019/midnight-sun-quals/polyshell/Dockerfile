FROM python:3.12-slim-bookworm
RUN pip3 install --no-cache-dir unicorn

ADD 1000words.txt server.py /app/
WORKDIR /app

CMD ["/usr/bin/env", "python3", "server.py", "0.0.0.0", "30000"]
