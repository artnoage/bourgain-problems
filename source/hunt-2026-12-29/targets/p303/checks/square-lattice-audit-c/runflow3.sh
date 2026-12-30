#!/bin/bash
# all flow runs of the final version, one after the other (1 core)
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 TMAX=600 EPS=0.003
python3 flow3.py 11 10 12 > runs/flow3_r10_s11.out 2>&1
python3 flow3.py 13 12 8  > runs/flow3_r12_s13.out 2>&1
python3 flow3.py 16 8 5   > runs/flow3_r8_s16.out 2>&1
python3 flow3.py 15 14 5  > runs/flow3_r14_s15.out 2>&1
python3 flow3.py 12 10 8  > runs/flow3_r10_s12.out 2>&1
python3 flow3.py 14 12 8  > runs/flow3_r12_s14.out 2>&1
echo finished > runs/flow3.done
