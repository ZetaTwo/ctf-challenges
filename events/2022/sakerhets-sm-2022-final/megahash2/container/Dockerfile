# Build context is the challenge root: build.py fills the templates with a
# fresh random GF(2^8) matrix (generate_parameters.py) and computes the target
# hash of the flag with node, producing html/megahash.js.
FROM node:22-slim AS build
RUN apt-get update && apt-get install -y --no-install-recommends python3 && rm -rf /var/lib/apt/lists/*
WORKDIR /build
COPY build.py generate_parameters.py *.tpl ./
RUN mkdir -p container/html && python3 build.py

FROM nginx
COPY container/html /usr/share/nginx/html
COPY --from=build /build/container/html/megahash.js /usr/share/nginx/html/megahash.js
COPY container/default.conf /etc/nginx/conf.d/default.conf
COPY container/certs/private.key /etc/ssl/private
COPY container/certs/cert.crt  /etc/ssl/certs
