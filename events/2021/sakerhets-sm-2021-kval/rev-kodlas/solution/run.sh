#!/bin/sh
# Build a Verilator simulation of the handout kodlas.v and run the recovery.
set -e
D=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
mkdir -p /tmp/build && cd /tmp/build
cp /handout/kodlas.v "$D/solve.cpp" .
verilator --cc kodlas.v --exe solve.cpp --public-flat-rw --build -o kodlas_solve
exec ./obj_dir/kodlas_solve
