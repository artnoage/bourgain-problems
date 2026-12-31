#!/bin/bash
cd "$(dirname "$0")"
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
for f in lcb lemma6_norms lemma6_small lemma7 counts thmG thmG_l2 greedy_test exact_and_L1 real63; do
  ( s=$(date +%s); python3 $f.py > logs/$f.log 2>&1; echo "exit code $? ; $(( $(date +%s)-s )) s" >> logs/$f.log ) &
done
wait
echo done > logs/ALL_DONE
