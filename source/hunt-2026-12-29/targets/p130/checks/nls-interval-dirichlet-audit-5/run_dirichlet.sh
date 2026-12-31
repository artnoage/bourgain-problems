#!/bin/bash
# illustration only: Galerkin system of the Dirichlet problem
{
for M in 4 8; do for A in 0.04 0.02 0.01 0.005 0.0025; do for s in 1 2 3 4 5 6; do echo "0 12 $M $A 1 2 10 0.005 $s"; done; done; done
for A in 0.05 0.025; do for r in 1 0.3 0.1; do for s in 1 2; do echo "1 12 $r $A 1 2 920 0.005 $s"; done; done; done
} | xargs -P 8 -L 1 ./dirichlet_sim | sort > dirichlet_sim.out
echo done >> dirichlet_sim.out
