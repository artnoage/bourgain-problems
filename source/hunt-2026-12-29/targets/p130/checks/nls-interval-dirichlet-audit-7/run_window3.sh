#!/bin/bash
# D (continued): finer points around the predicted resonance I_5 = 2|div_0|/|beta| + 1e-5, beta = b + 6 f2 I_1  (2.0e-4 for f=-y-y^2, 1.46e-4 for f=-y+y^2)
{
for x in 1.0e-4 1.3e-4 1.7e-4 1.8e-4 1.9e-4 2.0e-4 2.1e-4 2.2e-4; do echo "-1 -1 $x"; done
} | xargs -P 8 -L 1 bash -c 'echo "f=$0 y+ $1 y^2, I_5=$2: $(./resonant64 $0 $1 100000 0.001 5 1 0.1 0 5 $2 0 14 1e-5 1.5708 10 1e-5 0 11 1e-5 0)"' | sort > window_res3.out
