#!/bin/bash
export NUMBA_NUM_THREADS=1 OMP_NUM_THREADS=1
run() { python3 test_part2.py "$@" > part2_$(echo "$*" | tr ' ' '_').log 2>&1; }
run 6 1e-2 equal one 0.1 80 11
run 6 1e-2 out alt 0.1 80 12
run 6 1e-2 in one 0.1 80 13
run 3 1e-5 equal alt 0.1 80 14
run 2 1e-9 equal one 0.1 80 15
run 4 1e-2 equal one 0.05 40 16
echo done > part2_done
