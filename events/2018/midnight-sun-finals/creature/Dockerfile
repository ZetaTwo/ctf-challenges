# Packages the player handout creature.tgz (the Python core dump `creature`).
FROM debian:trixie-slim
COPY creature /dist/creature
RUN tar -C /dist -czf /creature.tgz creature
