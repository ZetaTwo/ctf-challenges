FROM docker.io/library/python:3-slim-bookworm

WORKDIR /app
COPY sms-client/requirements.txt .
RUN pip install -r requirements.txt

COPY sms-client/app.py .
COPY sms-client/templates ./templates

ENV DB_PATH="/var/run/sms-client.sqlite3"
ENV SMS_WEBHOOK_URL=""

EXPOSE 8000

CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:80", "app:app"]
