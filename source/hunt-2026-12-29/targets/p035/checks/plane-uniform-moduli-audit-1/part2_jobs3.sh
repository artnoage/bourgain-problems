#!/bin/bash
# the remaining series with the smaller constant c_1 in "Gauss"
export NUMBA_NUM_THREADS=1 OMP_NUM_THREADS=1
run() { C1GAUSS=$1; shift; export C1GAUSS; python3 test_part2.py "$@" > part2_c1=${C1GAUSS}_$(echo "$*" | tr ' ' '_').log 2>&1; }
run 0.002 4 1e-2 equal one 0.05 40 16
run 0.002 2 1e-9 equal one 0.1 80 15
run 0.002 6 1e-2 in one 0.1 80 13
echo done > part2_done3
