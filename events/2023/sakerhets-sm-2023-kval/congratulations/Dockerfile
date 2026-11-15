FROM python:3.12-slim AS builder
RUN apt-get update && apt-get install -y --no-install-recommends make && rm -rf /var/lib/apt/lists/*
WORKDIR /build
COPY src /build/src
COPY Makefile /build
RUN make build/index.html build/congratulations.js build/999999th-visitor-you-won.gif

FROM nginx:stable-alpine
COPY --from=builder /build/build/index.html /usr/share/nginx/html/index.html
COPY --from=builder /build/build/congratulations.js /usr/share/nginx/html/congratulations.js
COPY --from=builder /build/build/999999th-visitor-you-won.gif /usr/share/nginx/html/999999th-visitor-you-won.gif
