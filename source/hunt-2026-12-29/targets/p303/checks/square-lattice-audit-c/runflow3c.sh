#!/bin/bash
# single coins repeated: 13/2 (stopped because b_2 was almost exactly 0 at the start of a stage; now 0.0006 < b < 0.003) and 16/3 with a smaller EPS (a pair crosses N_1 on the approximated stratum)
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 TMAX=600
EPS=0.003 ONLY=2 python3 flow3.py 13 12 2 > runs/flow3_r12_s13b.out 2>&1
EPS=0.0006 ONLY=3 python3 flow3.py 16 8 3 > runs/flow3eps_r8_s16.out 2>&1
EPS=0.0006 ONLY=1,2 python3 flow3.py 11 10 2 > runs/flow3eps_r10_s11.out 2>&1
