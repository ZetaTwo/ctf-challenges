# Builds the challenge artifact (challenge.py, the source form of the player's
# compiled `snek`). The flag lives only in build.py and is baked into a CRC
# hash chain here; challenge.py carries only the encrypted hash, no flag.
FROM python:3.12-slim
WORKDIR /build
COPY build.py challenge_tpl.py ./
RUN python3 build.py >/dev/null
