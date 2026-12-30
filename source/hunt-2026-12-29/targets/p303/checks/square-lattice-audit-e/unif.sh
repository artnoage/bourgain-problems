#!/bin/bash
cd "$(dirname "$0")"
for sd in 1 2 3; do timeout 1200 python3 unif.py $sd 0.000001 0.1,0.05,0.025,0.0125 0.3,0.01,0.0001,0.000001 48 > out/unif_s${sd}.txt 2>&1; done
echo done > out/unif.done
