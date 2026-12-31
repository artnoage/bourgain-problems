#!/bin/bash
export NUMBA_NUM_THREADS=1 OMP_NUM_THREADS=1
run() { python3 test_long_front.py "$@" > long_front_$(echo "$*" | tr ' ' '_').log 2>&1; }
run -16 0.1 1e-4
run -32 0.1 1e-4
run -64 0.1 1e-4
run -96 0.1 1e-4
run -160 0.1 1e-4
run -64 0.05 1e-4
echo done > long_front_done
