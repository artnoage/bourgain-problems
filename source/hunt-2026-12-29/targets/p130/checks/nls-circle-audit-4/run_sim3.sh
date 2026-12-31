#!/bin/bash
# modes -2..2, all a_n = A; data far from the resonance (0.6 A <= |k.I| <= 0.9 A), times 5/A^2
rm -f sim3.out
( for A in 0.004 0.002 0.001 0.0005; do for s in 1 2 3; do
  T=$(python3 -c "print(5/$A**2)")
  echo "./nls_sim 2 0 $A 1 2 $T 0.02 $s 2"
done; done ) | xargs -P 2 -I{} sh -c '{} >> sim3.out'
echo done >> sim3.out
