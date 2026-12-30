#!/bin/bash
cd "$(dirname "$0")/.."
rm -f run/hp_batch3.done
( python3 code/geohp.py 77 15 4 0.02 200 768 > run/geohp_sp4_0.02.txt 2>&1 ) &
( python3 code/geohp.py 77 15 5 0.02 200 768 > run/geohp_sp5_0.02.txt 2>&1 ) &
( python3 code/geohp.py 501 60 0 0 200 256 > run/geohp_haar_501.txt 2>&1 ) &
( python3 code/geohp.py 502 60 0 0 200 256 > run/geohp_haar_502.txt 2>&1 ) &
( python3 code/geohp.py 503 60 0 0 200 256 > run/geohp_haar_503.txt 2>&1 ) &
wait
echo done > run/hp_batch3.done
