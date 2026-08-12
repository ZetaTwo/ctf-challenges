FROM docker.io/library/python:3-slim-bookworm

WORKDIR /app
COPY src/requirements.txt .
RUN pip install -r requirements.txt

COPY src/app.py .
COPY src/templates ./templates

ENV DB_PATH="/var/run/challenge.sqlite"
ENV SMS_API_BASE_URL=""
ENV SMS_API_USERNAME=""
ENV SMS_API_PASSWORD=""
ENV SMS_API_NUMBER="+46700000002"
ENV FLAG="SSM{placeholder-flag}"

EXPOSE 8000

CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:80", "app:app"]
