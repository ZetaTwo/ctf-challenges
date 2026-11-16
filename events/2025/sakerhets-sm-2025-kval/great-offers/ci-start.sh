#!/bin/sh
set -e
# challenge app on :5000, talking back to the sms frontend on localhost:80
cd /app/challenge
DB_PATH="$DB_PATH_CHALLENGE" \
SMS_API_BASE_URL="http://localhost:80" \
  gunicorn -w 2 -b 127.0.0.1:5000 app:app &

# sms frontend on :80 (player-facing), webhooking the challenge on localhost:5000
cd /app/sms
DB_PATH="$DB_PATH_SMS" \
SMS_WEBHOOK_URL="http://localhost:5000/sms" \
  exec gunicorn -w 2 -b 0.0.0.0:80 app:app
