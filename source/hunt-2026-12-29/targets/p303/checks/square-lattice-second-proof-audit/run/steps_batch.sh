#!/bin/bash
cd "$(dirname "$0")/.."
for s in 101 102 103; do code/geo3 $s 40 0 0 200 > run/geo3_steps_$s.txt 2>&1 & done; wait; echo done > run/steps_batch.done
