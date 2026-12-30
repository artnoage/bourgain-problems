#!/bin/bash
# explicit-constant test of (7.5) at several scales; one thread, low priority, each run < 2 minutes
cd "$(dirname "$0")" || exit 1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
: > out/t3_explicit.txt
for p in "1e-2 1e-6" "1e-4 1e-8" "1e-6 1e-10" "1e-8 1e-12" "1e-10 1e-14" "1e-3 1e-14"; do
  set -- $p
  echo "\$ python3 t3_explicit.py $1 $2 60 5" >> out/t3_explicit.txt
  timeout 119 nice -n 10 python3 t3_explicit.py "$1" "$2" 60 5 >> out/t3_explicit.txt 2>&1
  echo "exit code $?" >> out/t3_explicit.txt
done
echo ALL DONE >> out/t3_explicit.txt
