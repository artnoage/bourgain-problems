#!/bin/bash
export NUMBA_NUM_THREADS=1 OMP_NUM_THREADS=1
run() { python3 test_cantor.py "$@" > cantor_$(echo "$*" | tr ' ' '_').log 2>&1; }
run 2 0.05 0.5 0.1
run 3 0.05 0.5 0.1
run 4 0.05 0.5 0.1
run 5 0.05 0.5 0.1
run 5 0.05 0.9 0.1
run 6 0.1 0.5 0.1
echo done > cantor_done
