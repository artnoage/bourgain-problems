#!/bin/bash
# bmode vmode gauge
for eps in 1e-3 1e-4 1e-5 1e-6; do
  T=$(python3 -c "print(100/float('$eps')**0.5)")
  ./chain 4 $eps $T 0.05 2000 0 0 1 1
done
echo "---- b alternating, V=0, all monomials, T = 1/eps"
for eps in 1e-3 1e-4 1e-5 ; do
  T=$(python3 -c "print(1/float('$eps'))")
  ./chain 4 $eps $T 0.05 2000 1 0 1 0
done
echo "---- b = 1, V = -1.5 b (frequencies around 0), all monomials"
for eps in 1e-3 1e-4 1e-5 1e-6; do
  T=$(python3 -c "print(100/float('$eps')**0.5)")
  ./chain 4 $eps $T 0.05 2000 0 1 1 0
done
echo "---- b = 1, V = 0.37, all monomials"
for eps in 1e-3 1e-4 1e-5 1e-6; do
  T=$(python3 -c "print(100/float('$eps')**0.5)")
  ./chain 4 $eps $T 0.05 2000 0 2 1 0
done
echo done
