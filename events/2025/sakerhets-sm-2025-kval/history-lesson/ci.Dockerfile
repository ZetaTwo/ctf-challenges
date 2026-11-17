# CI build: the Makefile's `build/` step, the player handout and the served
# image in one Dockerfile. Dockerfile and kernel.Dockerfile stay as shipped
# (both are part of historylesson.zip); the kernel/initramfs stages below
# mirror kernel.Dockerfile. The real flag comes in as the FLAG build arg; the
# handout's initramfs keeps the placeholder flag.
FROM debian:bookworm-slim AS build_base
ARG DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get -y install build-essential flex bison bc cpio curl libelf-dev

FROM build_base AS build_fs
RUN mkdir -p /build
WORKDIR /build
RUN curl -sS https://busybox.net/downloads/busybox-1.37.0.tar.bz2 | tar jxf -
WORKDIR /build/busybox-1.37.0
RUN make clean && make defconfig && make -j4 install
RUN chmod +s _install/bin/busybox
RUN for lib in $(ldd _install/bin/busybox | grep -o '/lib[^ ]*'); do cp --parents ${lib} _install/; done
COPY src/init _install
RUN chmod +x _install/init

FROM build_fs AS build_fs_dist
RUN echo "SSM{placeholder_flag}" > _install/flag
RUN chmod 400 _install/flag
RUN cd _install && find . -print0 | cpio --create --format=newc --reproducible --null | gzip -c > /build/initramfs.cpio.gz

FROM build_fs AS build_fs_server
ARG FLAG="SSM{placeholder_flag}"
RUN echo ${FLAG} > _install/flag
RUN chmod 400 _install/flag
RUN cd _install && find . -print0 | cpio --create --format=newc --reproducible --null | gzip -c > /build/initramfs.cpio.gz

FROM build_base AS build_kernel
WORKDIR /build
RUN curl -sS https://cdn.kernel.org/pub/linux/kernel/v6.x/linux-6.11.7.tar.xz | tar Jxf -
WORKDIR /build/linux-6.11.7
COPY src/kernel.config kernel/configs/kernel.config
RUN make allnoconfig && make kernel.config && make -j4
COPY src/01-wait4.patch wait4.patch
RUN patch -p1 < wait4.patch
RUN make -j

# Player handout: the same file set as the original historylesson.zip.
FROM debian:bookworm-slim AS handout
RUN apt-get update && apt-get -y install zip
WORKDIR /dist
COPY src/01-wait4.patch src/init src/kernel.config src/run.sh src/
COPY dist/Makefile dist/
COPY Dockerfile kernel.Dockerfile ./
COPY --from=build_kernel /build/linux-6.11.7/arch/x86/boot/bzImage build/bzImage
COPY --from=build_fs_dist /build/initramfs.cpio.gz build/initramfs-dist.cpio.gz
RUN zip -X /historylesson.zip src/01-wait4.patch src/init src/kernel.config src/run.sh dist/Makefile build/bzImage build/initramfs-dist.cpio.gz Dockerfile kernel.Dockerfile

# Served image: as Dockerfile, with the server initramfs.
# CI serving: nsjail in port mode runs run.sh (QEMU) per connection, instead
# of the shipped pwn.red/jail. The jail needs cgroup delegation the Dagger
# sandbox denies, and only sandboxes the outer process — the challenge's
# isolation is the QEMU VM itself, which this keeps. The shipped Dockerfile is
# the real (jailed, PoW) deploy. QEMU needs a large address space and many
# fds/threads, so those rlimits are lifted.
FROM debian:bookworm-slim AS app
ARG DEBIAN_FRONTEND="noninteractive"
RUN apt-get update && apt-get -y install qemu-system-x86 && rm -rf /var/lib/apt/lists/*
WORKDIR /app/
COPY src/run.sh ./run
RUN chmod 755 ./run
RUN mkdir build
COPY --from=build_fs_server /build/initramfs.cpio.gz ./build/initramfs.cpio.gz
COPY --from=build_kernel /build/linux-6.11.7/arch/x86/boot/bzImage ./build/bzImage

FROM ghcr.io/google/nsjail/nsjail:latest
ARG DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y netcat-traditional && rm -rf /var/lib/apt/lists/*
COPY --from=app / /chroot
COPY --from=handout /historylesson.zip /historylesson.zip
EXPOSE 31337
ENTRYPOINT ["nsjail", "--port", "31337", "--chroot", "/chroot/", "--cwd", "/app", \
            "--time_limit", "0", "--tmpfsmount", "/tmp", \
            "--bindmount", "/dev/null", "--bindmount", "/dev/zero", \
            "--bindmount", "/dev/random", "--bindmount", "/dev/urandom", \
            "--rlimit_as", "max", "--rlimit_nofile", "max", "--rlimit_nproc", "max", \
            "/app/run"]
HEALTHCHECK --start-period=20s --start-interval=1s CMD nc -zv 127.0.0.1 31337 || exit 1
