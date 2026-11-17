# Packages the player handout starcraft1-dist.tgz with the author's
# build-dist.sh. Only the handout is built; the challenge itself ran in a
# Windows VM (StarCraft + PvPGN), see challenge-setup/.
FROM debian:trixie-slim
WORKDIR /build
COPY build-dist.sh INSTRUCTIONS.md ./
COPY sc-materials/Starcraft.1.16.1.eudenable.patch sc-materials/
COPY challenge-setup/install_gateway.bat challenge-setup/
RUN sh build-dist.sh
