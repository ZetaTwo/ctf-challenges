# Pinned: app.py uses the crypt module, removed in Python 3.13
FROM python:3.12-alpine

COPY src/ /
RUN pip3 install -r requirements.txt
# Seed the database (random admin password) and package the player handout.
COPY dev/generate.py /tmp/generate.py
RUN python3 /tmp/generate.py challenge.sqlite && rm /tmp/generate.py \
 && mkdir -p /dist && tar -czf /dist/secretdiary.tgz app.py

EXPOSE 5000
ENV FLASK_APP app.py

CMD [ "gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:app" ]
