#!/bin/bash
cd "$(dirname "$0")"
for sd in 2 4 5; do timeout 1700 python3 crittest.py $sd 1e-4 > out/crit_s${sd}_h1e-4.txt 2>&1 & done
wait; echo done > out/crit2.done
