# Copyright 2020 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
# Build stage (was build.dockerfile): src/Makefile builds the emulator and the
# firmware, and verify.py round-trips test messages and writes the flag
# transmission. The upstream libraries are pinned: their current heads no
# longer build here (redcode/Z history was rewritten in 2022, so Z is its
# oldest surviving commit; the rest are their last commits before the CTF).
FROM ubuntu:20.04 as build

RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -yq --no-install-recommends build-essential git ca-certificates clang premake4 sdcc python3 python3-pip
RUN pip3 install pycryptodome

ARG Z_REV=21262e974faccee05505544f3dc1e81939dd957c
ARG Z80_REV=b60d21889e246250ee0cac63bd6c64230959fe3c
ARG IHEX_REV=509781c28ef0ce7dc02361588e6b4cf6a7ef818b
ARG TINY_AES_REV=12e7744b4919e9d55de75b7ab566326a1c8e7a67
RUN mkdir /build && cd /build \
 && git clone -q https://github.com/redcode/Z && git -C Z checkout -q $Z_REV \
 && git clone -q https://github.com/redcode/Z80 && git -C Z80 checkout -q $Z80_REV \
 && git clone -q https://github.com/arkku/ihex && git -C ihex checkout -q $IHEX_REV \
 && git clone -q https://github.com/kokke/tiny-AES-c && git -C tiny-AES-c checkout -q $TINY_AES_REV
COPY src/ /build/
RUN make -C /build

FROM ubuntu:20.04 as chroot

RUN /usr/sbin/useradd --no-create-home -u 1000 user
RUN apt-get update && apt-get install -y python3

COPY --from=build /build/emulator /home/user/
COPY server.py /home/user/

FROM gcr.io/kctf-docker/challenge@sha256:56f7dddff69d08d4d19f4921c724d438cf4d59e434c601f9776fd818368b7107

COPY --from=chroot / /chroot

COPY nsjail.cfg /home/user/

# Player handout (attachments/): firmware and the captured transmission.
COPY --from=build /build/firmware.ihx /build/captured_transmission.dat /dist/

CMD kctf_setup && \
    kctf_drop_privs \
    socat \
      TCP-LISTEN:1337,reuseaddr,fork \
      EXEC:"kctf_pow nsjail --config /home/user/nsjail.cfg -- /usr/bin/python3 /home/user/server.py"
