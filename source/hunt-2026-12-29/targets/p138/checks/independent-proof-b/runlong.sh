#!/bin/bash
cd "$(dirname "$0")"
rm -f sim_long.txt
for T in 5000 20000 100000; do
 for l in 1.5 2.0; do
  ./sim_long 2 $l 0.01 $T 0.05 16 1 >> sim_long.txt
 done
done
for T in 2000 10000 40000; do
 ./sim_long 3 2.0 0.01 $T 0.02 16 1 >> sim_long.txt
done
echo done >> sim_long.txt
