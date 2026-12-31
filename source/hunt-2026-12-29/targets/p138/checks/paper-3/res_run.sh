#!/bin/bash
# resonant model: fraction of data with a large oscillation, T = 500 eps^{-1/2}, dt = 0.2
for e in 1e-2 1e-3 1e-4 1e-5 1e-6; do
  T=$(python3 -c "print(500*$e**-0.5)")
  for p in 0 1 2 3; do
    ./resonant_model 3 2 $e $T 0.2 $((p*100)) $((p*100+100)) > res/N3M2_${e}_$p.txt &
  done; wait
  for p in 0 1 2 3; do
    ./resonant_model 4 1 $e $T 0.2 $((p*100)) $((p*100+100)) > res/N4M1_${e}_$p.txt &
  done; wait
done
echo done > res/DONE
