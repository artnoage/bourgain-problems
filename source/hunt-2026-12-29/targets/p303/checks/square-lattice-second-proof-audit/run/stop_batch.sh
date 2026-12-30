#!/bin/bash
cd "$(dirname "$0")/.."
for t in 1e-9 1e-8 1e-7; do ( PROG=1 ONLY=102 SHOW=1 TOL=$t stdbuf -oL code/seg3p 42 1 c 5 8 > run/seg3_stop_tol$t.txt 2> run/seg3_stop_tol$t.prog; echo done >> run/seg3_stop_tol$t.prog ) & done; wait
