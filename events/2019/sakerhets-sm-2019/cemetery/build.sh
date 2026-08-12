#!/bin/sh

set -e

FLAG='SSM{angr_l3ads_t0_the_darK_s1d3}'

./generate-flag.py $FLAG > check-flag.c
gcc -O0 -S -o check-flag.s check-flag.c
./obfuscate.py check-flag.s > check-flag-obfuscated.s
gcc -O0 -o cemetery challenge.c check-flag-obfuscated.s
strip cemetery
./cemetery $FLAG && echo "Challenge built and verified" || echo "Failed to verify challenge"
