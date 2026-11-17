# Build context is the challenge root: build.py fills the templates and
# computes the target hash of the flag with node, producing html/megahash.js.
FROM node:22-slim AS build
RUN apt-get update && apt-get install -y --no-install-recommends python3 && rm -rf /var/lib/apt/lists/*
WORKDIR /build
COPY build.py *.tpl ./
RUN mkdir -p container/html && python3 build.py

FROM nginx
COPY container/html /usr/share/nginx/html
COPY --from=build /build/container/html/megahash.js /usr/share/nginx/html/megahash.js
