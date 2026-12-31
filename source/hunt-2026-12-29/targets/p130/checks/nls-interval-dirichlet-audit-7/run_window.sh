#!/bin/bash
# D. lower end of the window (d): f=-y+y^2, I_1=0.1, quadruple (5,14;10,11), I_14=I_10=I_11=1e-5, T=1e5; I_5 is varied.
# For b<0 the twist of the mode 5, +|b| I_5/2, can compensate the shift -(b^2/4) I_1^2 kappa.z by the low mode.
r(){ echo "$1 $(./resonant64 ${@:2})"; }
{
for b in -1 1; do
for x in 0.5e-4 1.5e-4 2.3e-4 2.7e-4 2.9e-4 3.1e-4 3.3e-4 3.7e-4 4.5e-4 6.0e-4; do echo "$b $x"; done; done | xargs -P 8 -L 1 bash -c 'echo "f=$0 y+y^2, I_5=$1: $(./resonant64 $0 1 100000 0.001 5 1 0.1 0 5 $1 0 14 1e-5 1.5708 10 1e-5 0 11 1e-5 0)"'
} | sort > window_res.out
