#!/bin/bash
# dependence of the mode-1 runs on the time step and on the size r of the four modes (seed 1, A=0.05)
{
for r in 0.1 0.01 0.001; do for dt in 0.005 0.0025; do echo "1 12 $r 0.05 1 2 920 $dt 1"; done; done
for r in 0.1 0.001; do echo "1 12 $r 0.05 1 2 920 0.00125 1"; done
} | xargs -P 8 -L 1 stdbuf -oL ./dirichlet_sim > mode1_dt.out
echo done >> mode1_dt.out
