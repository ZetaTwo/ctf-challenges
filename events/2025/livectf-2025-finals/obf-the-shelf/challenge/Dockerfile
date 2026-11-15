# The 2025 finals base was never published; quals-nsjail (2025-04) is the
# same image with the qualifiers run.sh.
FROM livectf/livectf:quals-nsjail AS base

FROM base AS build

# Space-separated list of required packages
ARG REQUIRED_PACKAGES="wine wine32 unzip git wget"

ARG DEBIAN_FRONTEND=noninteractive
RUN dpkg --add-architecture i386 && \
    apt-get update && \
    apt-get install -y --no-install-recommends \
    ${REQUIRED_PACKAGES} \
    && rm -rf /var/lib/apt/lists/*


RUN wget https://download.savannah.gnu.org/releases/tinycc/tcc-0.9.27-win32-bin.zip \
    && unzip tcc-0.9.27-win32-bin.zip -d /

# Pinned: upstream master has moved on since DEF CON 33 (2025-08)
RUN git clone https://github.com/DosX-dev/obfus.h /obfus.h \
    && git -C /obfus.h checkout a67cb0ef1f5eb4649858a1baed8e358c638298da

COPY build.sh /build.sh
COPY src/ /src/

RUN mkdir /build /handout

WORKDIR /
RUN /build.sh
RUN tar -czf /handout.tar.gz /handout

FROM base AS run

ARG REQUIRED_PACKAGES="wine wine32"
ARG DEBIAN_FRONTEND=noninteractive
RUN dpkg --add-architecture i386 && \
    apt-get update && \
    apt-get install -y --no-install-recommends \
    ${REQUIRED_PACKAGES} \
    && rm -rf /var/lib/apt/lists/*

COPY --from=build /build/challenge.exe /home/livectf/
COPY src/server.sh /home/livectf/challenge
COPY nsjail.conf /home/livectf/nsjail.conf
COPY --from=build /handout.tar.gz /handout.tar.gz
COPY --chown=root:flag config.toml /home/livectf/.config.toml
RUN chmod 440 /home/livectf/.config.toml
