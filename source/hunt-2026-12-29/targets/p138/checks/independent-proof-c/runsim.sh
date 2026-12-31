#!/bin/bash
# N b c theta lam0 T h samples
for th in 0.5 0.01; do
 for l0 in 0.5 1 1.5 2 3; do
  for N in 2 3 5; do
   ./simul $N 1 1 $th $l0 20000 0.02 48
  done
 done
done
for l0 in 1 2; do ./simul 3 1 -3 0.5 $l0 20000 0.02 48; ./simul 3 -1 1 0.5 $l0 20000 0.02 48; ./simul 3 0 1 0.5 $l0 20000 0.02 48; done
./simul 2 1 1 0.5 1 1000000 0.02 16
./simul 2 1 1 0.5 2 1000000 0.02 16
echo DONE
