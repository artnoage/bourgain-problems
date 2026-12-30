#!/bin/bash
cd "$(dirname "$0")/.."
rm -f run/hp_batch2.done
for sp in 1 8; do
 ( for eps in 0.2 0.02; do python3 code/geohp.py 77 25 $sp $eps 200 256 > run/geohp_sp${sp}_${eps}.txt 2>&1; done ) &
done
wait
echo done > run/hp_batch2.done
