#!/bin/bash
# waits for runflow3.sh, then repeats the coins that stopped at the start of a stage because mu_j could not be determined (coins 5, 6, 12 of seed 11)
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 TMAX=600 EPS=0.003
ONLY=5,6,12 python3 flow3.py 11 10 12 > runs/flow3_r10_s11b.out 2>&1
ONLY=2 python3 flow3.py 13 12 2 > runs/flow3_r12_s13b.out 2>&1
