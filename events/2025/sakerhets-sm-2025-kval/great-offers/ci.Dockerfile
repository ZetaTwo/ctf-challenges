# CI-only single-container deploy: the real challenge ships `challenge` and
# `sms` as two services that call each other (SMS_API_BASE_URL / SMS_WEBHOOK_URL).
# The CI runner binds sidecars one-way only, so the mutual dependency is
# collapsed onto localhost here. Challenge logic is unchanged.
FROM python:3-slim-bookworm

WORKDIR /app
COPY src/requirements.txt /app/req.txt
RUN pip install --no-cache-dir -r /app/req.txt

COPY src/ /app/challenge/
COPY sms-client/ /app/sms/
COPY ci-start.sh /app/ci-start.sh
RUN chmod +x /app/ci-start.sh

ENV DB_PATH_CHALLENGE=/tmp/challenge.sqlite \
    DB_PATH_SMS=/tmp/sms.sqlite3 \
    SMS_API_USERNAME="" \
    SMS_API_PASSWORD="" \
    SMS_API_NUMBER="+46700000002" \
    FLAG="SSM{placeholder}"

EXPOSE 80
CMD ["/app/ci-start.sh"]
