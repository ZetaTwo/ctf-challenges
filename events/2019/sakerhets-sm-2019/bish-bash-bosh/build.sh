#!/bin/sh

FLAG="SSM{b1ng0_b@ng0_BONGO_sn34ky_b34ky_l1k3}"

gcc -Wall -std=c99 -o generate_flag -DGENERATE_HASH bishbashbosh.c
echo -n 'static const unsigned char flag[] = "' > flag.h
./generate_flag "$FLAG" >> flag.h
echo '";' >> flag.h
rm generate_flag
gcc -Wall -std=c99 -o bishbashbosh bishbashbosh.c
strip bishbashbosh
rm flag.h
./bishbashbosh $FLAG
./bishbashbosh "NOT_THE_FLAG"
