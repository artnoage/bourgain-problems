#!/bin/bash
# Second complete run of the test programs with new seeds; every output is saved in out2_*.txt.
# Needs python3 with numpy and scipy (test_sec7_comb.py and test_sec2_big.py need only python3).
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1
python test_sec4.py > out2_sec4.txt 2>&1
for m in none no_e l_short l_nos e_same d4 d3 d2; do python mut_sec2.py 777 150 $m; done > out2_mut.txt 2>&1
for s in 501 502 503 504 505 506 507 508; do python test_sec2_big.py $s 4000; done > out2_sec2_big.txt 2>&1
for s in 511 512 513 514; do python test_sec5.py $s 6000; done > out2_sec5.txt 2>&1
for s in 521 522 523 524; do python test_sec34.py $s 3000; done > out2_sec34.txt 2>&1
for s in 531 532; do python test_sec0_10.py $s 3000; done > out2_sec0_10.txt 2>&1
for s in 541 542; do python test_sec12.py $s 600; done > out2_sec12.txt 2>&1
for s in 551 552 553 554; do python test_sec7.py $s 400 rich; done > out2_sec7.txt 2>&1
for s in 561 562; do python test_sec7.py $s 200; done > out2_sec7_plain.txt 2>&1
echo finished > out2_done.txt
