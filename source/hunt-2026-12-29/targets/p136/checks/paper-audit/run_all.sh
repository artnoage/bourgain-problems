#!/bin/sh
# Runs all checks and writes their output to logs/. Needs python3 with sympy, mpmath, numpy, scipy and gcc.
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
for s in c1_chain c2_params c3_misc c5_F6 c6_rem33 c7_lemma32 c10_slow_system c9_barrier_model c8_subsolution; do
  python3 $s.py > logs/$s.log 2>&1
done
gcc -O2 -o c4 c4_sextuple.c -lm && for a in '15 60' '20 60' '24 70' '35 70' '48 70'; do ./c4 $a; done > logs/c4_sextuple.log 2>&1
rm -f c4
echo finished >> logs/DONE
