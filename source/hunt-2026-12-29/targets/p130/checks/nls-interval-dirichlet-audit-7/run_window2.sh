#!/bin/bash
# D. lower end of the window (d): f=-y-y^2, I_1=0.1, quadruple (5,14;10,11), I_14=I_10=I_11=1e-5, T=1e5; I_5 is varied.
{
for x in 0.5e-4 1.5e-4 2.3e-4 2.7e-4 2.9e-4 3.0e-4 3.1e-4 3.2e-4 3.3e-4 3.4e-4 3.5e-4 3.7e-4 4.0e-4 4.5e-4 6.0e-4 1.0e-3; do echo "-1 -1 $x"; done
for x in 2e-5 4e-5 5e-5 6e-5 6.5e-5 7e-5 8e-5 1e-4; do echo "-1 1 $x"; done
} | xargs -P 8 -L 1 bash -c 'echo "f=$0 y+ $1 y^2, I_5=$2: $(./resonant64 $0 $1 100000 0.001 5 1 0.1 0 5 $2 0 14 1e-5 1.5708 10 1e-5 0 11 1e-5 0)"' | sort > window_res2.out
