#!/bin/bash
# Runs every test of report B; the outputs go to out/ . Needs python3 (numpy, sympy, mpmath) and g++ with OpenMP.
cd "$(dirname "$0")"; mkdir -p out; O=out
g++ -O3 -march=native -fopenmp -ffast-math -o t6_max t6_max.cpp
g++ -O3 -march=native -fopenmp -ffast-math -o t9_interval t9_interval.cpp
if [ "$1" != "cpp" ]; then
for f in t1_lemma42 t2_mask t3_counts t4_param t5_separation t5b_separation t7_lemma52 t8_decimation t10_second t11_masks_form t12_pureshell; do
  python3 $f.py > $O/$f.txt 2>&1; echo "exit $?" >> $O/$f.txt
done; fi
( echo "--- family (ii) squares, input on one translate (mode 0)"; for R in 4 6 8 11 13 16; do ./t6_max $R 0 0 3000 5 40; done
  for R in 20 24 32; do ./t6_max $R 0 0 800 4 14; done
  echo "--- family (i) squarefree, squares"; for R in 6 10 14 20 28; do ./t6_max $R 1 0 1200 5 20; done
  echo "--- family (i) squarefree, cubic n^3+n"; for R in 6 10 14 20 28; do ./t6_max $R 2 0 1200 5 20; done
  echo "--- full group input (mode 1), squares"; for R in 3 4 5 6; do ./t6_max $R 0 1 600 4 25; done ) > $O/t6_max.txt 2>/dev/null
( echo "squares, all denominators, H_R"; for R in 3 4 5 6 7 8 9; do ./t9_interval $R 0 3.001 6 4 14 1; done
  echo "cubes n^3, squarefree, H_R"; for R in 3 5 7 9; do ./t9_interval $R 3 3.001 6 4 14 1; done
  echo "cubes n^3, all denominators, H_R^+"; for R in 3 4 5; do ./t9_interval $R 2 4.001 6 4 14 1; done ) > $O/t9_interval.txt 2>&1
echo done > $O/ALL_DONE
