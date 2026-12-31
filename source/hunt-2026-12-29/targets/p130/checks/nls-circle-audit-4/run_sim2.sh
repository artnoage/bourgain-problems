#!/bin/bash
# modes -2..2, all a_n = A; generic and exactly resonant data, times 5/A^2
rm -f sim2.out
( for A in 0.004 0.002 0.001 0.0005 0.00025; do for s in 1 2 3; do for r in 0 1; do
  T=$(python3 -c "print(5/$A**2)")
  echo "./nls_sim 2 0 $A 1 2 $T 0.02 $s $r"
done; done; done ) | xargs -P 7 -I{} sh -c '{} >> sim2.out'
echo done >> sim2.out
