#!/bin/bash
export OMP_NUM_THREADS=8
for ka in 1e-2 1e-4; do
 for mode in 2 3 4 5 6 7 8; do
  timeout 600 ./test_chain15 2 $ka $mode 3
 done
done
for mode in 2 3 4 5 8; do timeout 900 ./test_chain15 5 1e-3 $mode 3; done
for mode in 4 8; do timeout 1500 ./test_chain15 9 1e-3 $mode 2; done
