#!/bin/bash
cd "$(dirname "$0")/.."
export OMP_NUM_THREADS=1
( for r in 8 10 12 14 16; do echo "code/seg2 31 4 r 6 $r > run/seg2_r_${r}_31.txt 2>&1"; done
  for r in 8 10 12 14; do echo "code/seg2 41 4 c 5 $r > run/seg2_c_${r}_41.txt 2>&1"; done
  for r in 8 10 12 14 16; do echo "code/seg2 32 4 r 6 $r > run/seg2_r_${r}_32.txt 2>&1"; done
  for r in 8 10 12 14; do echo "code/seg2 42 4 c 5 $r > run/seg2_c_${r}_42.txt 2>&1"; done
  echo "code/seg2 11 5 c 4 8 > run/seg2_c_8_11.txt 2>&1" ) | xargs -P 3 -I{} bash -c '{}'
echo done > run/seg_batch.done
