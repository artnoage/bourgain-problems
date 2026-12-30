#!/bin/bash
# Numerical tests for AUDIT.md, Section 8 (evidence only). Outputs go to out/.
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
mkdir -p out
[ -f ids.so ] || gcc -O3 -march=native -shared -fPIC -o ids.so ids.c -lm -fopenmp
for t in t1_lyap t2_zeros t2_a2 run_a2 t3_labels t3_a2 t4_slopes t4_a2 t5_misc t5a t5b t6_res t7_disc t10_line t10b_cross t10c_mass; do echo $t; done | xargs -P 7 -I{} bash -c 'python3 {}.py > out/{}.out 2> out/{}.err; echo {} $? >> out/status'
python3 t8_ld.py > out/t8.out
python3 t9_cancel.py > out/t9.out
echo finished >> out/status
