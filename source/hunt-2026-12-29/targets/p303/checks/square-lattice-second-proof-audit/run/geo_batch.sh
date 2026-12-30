#!/bin/bash
cd "$(dirname "$0")/.."
export OMP_NUM_THREADS=1
( for s in 101 102 103 104 105 106; do echo "code/geo $s 150 0 0 200 > run/geo_haar_$s.txt 2>&1"; done
  for sp in 1 2 3 4 5 6 7 8; do for e in 0.2 0.02; do echo "code/geo $((200+sp)) 40 $sp $e 200 > run/geo_sp${sp}_$e.txt 2>&1"; done; done ) | xargs -P 5 -I{} bash -c '{}'
echo done > run/geo_batch.done
