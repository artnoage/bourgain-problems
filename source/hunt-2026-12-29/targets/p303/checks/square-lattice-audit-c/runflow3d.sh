#!/bin/bash
# coins that reached the time limit of 600 s, repeated with a larger limit
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 TMAX=4000 EPS=0.003
ONLY=6 python3 flow3.py 12 10 6 > runs/flow3_r10_s12b.out 2>&1
ONLY=5 python3 flow3.py 16 8 5 > runs/flow3_r8_s16b.out 2>&1
