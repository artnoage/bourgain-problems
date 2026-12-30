#!/bin/bash
cd "$(dirname "$0")"
for lam in 0.001 0.0001 0.00001; do timeout 1500 python3 m1test.py 2 $lam 0.1 240 0.3 > out/ev_s2_l${lam}_e0.1.txt 2>&1; done
timeout 1500 python3 m1test.py 4 0.1 0.000001 96 0.3,0.01,0.0001,0.000001 > out/m1_s4_l0.1_e1e-6.txt 2>&1
timeout 1500 python3 m1test.py 6 0.05 0.000001 96 0.3,0.01,0.0001,0.000001 > out/m1_s6_l0.05_e1e-6.txt 2>&1
timeout 1500 python3 m1test.py 3 0.05 0.05 432 0.3,0.06 > out/m1_s3_l0.05_e0.05.txt 2>&1
timeout 1500 python3 m1test.py 1 0.001 0.000001 96 0.3,0.0001,0.0000001 > out/m1_s1_l0.001_e1e-6.txt 2>&1
echo done > out/batch3.done
