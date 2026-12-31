#!/bin/bash
# the same sources with a smaller constant c_1 in "Gauss" (c_1 must be small compared with exp(-2*(4/3)*...), because l may grow by exp(2/3 x))
export NUMBA_NUM_THREADS=1 OMP_NUM_THREADS=1
run() { C1GAUSS=$1; shift; export C1GAUSS; python3 test_part2.py "$@" > part2_c1=${C1GAUSS}_$(echo "$*" | tr ' ' '_').log 2>&1; }
run 0.002 6 1e-2 out alt 0.1 80 12
run 0.002 3 1e-5 equal alt 0.1 80 14
run 0.002 6 1e-2 equal one 0.1 80 11
echo done > part2_done2
