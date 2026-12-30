#!/bin/bash
# the same for eps 0.02
cd "$(dirname "$0")/.."
rm -f run/sp7b_batch.done
while [ ! -f run/sp7_batch.done ]; do sleep 5; done
job() { c=$1; COIN="$(python3 code/coinstr.py 77 7 0.02 $c)" PRINTC=1 timeout 3000 ./code/seg4 1 1 i 3 16 > run/seg4_sp7_0.02_coin$c.txt 2>&1; python3 code/nearfold.py run/seg4_sp7_0.02_coin$c.txt > run/near_sp7_0.02_coin$c.txt 2>&1; }
export -f job
seq 0 24 | xargs -P 5 -I{} bash -c 'job {}'
echo done > run/sp7b_batch.done
