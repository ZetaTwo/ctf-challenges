# keystore.py is Python 2 code.
FROM python:2.7-slim

COPY src/requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt

#create ctf-user
RUN groupadd -r ctf && useradd -r -g ctf ctf

#add chall items
ADD src/keystore.py /home/ctf/keystore.py
ADD src/static/index.html /home/ctf/static/index.html
# Player handout: the corrupted capture, packaged as shipped.
COPY src/capture_corrupted.pcap /tmp/handout/src/capture_corrupted.pcap
RUN tar -C /tmp/handout -czf /whistleblower.tar.gz src && rm -rf /tmp/handout

#set some proper permissions
RUN chown -R root:ctf /home/ctf
RUN chmod 750 /home/ctf/keystore.py
RUN chmod 750 /home/ctf/static/index.html

ENV FLASK_APP=keystore.py

WORKDIR /home/ctf
EXPOSE 80
CMD ["flask", "run", "--port=80", "--host=0.0.0.0"]
