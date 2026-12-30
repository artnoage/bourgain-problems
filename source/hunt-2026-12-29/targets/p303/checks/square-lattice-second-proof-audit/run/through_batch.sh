#!/bin/bash
cd "$(dirname "$0")/.."
rm -f run/through_batch.done
export THROUGH=1
( python3 code/geohp.py 77 25 6 0.2 200 256 > run/geohpT_sp6_0.2.txt 2>&1 ) &
( python3 code/geohp.py 77 25 6 0.02 200 256 > run/geohpT_sp6_0.02.txt 2>&1 ) &
wait
( python3 code/geohp.py 601 60 0 0 200 256 > run/geohpT_haar_601.txt 2>&1 ) &
( python3 code/geohp.py 602 60 0 0 200 256 > run/geohpT_haar_602.txt 2>&1 ) &
wait
echo done > run/through_batch.done
