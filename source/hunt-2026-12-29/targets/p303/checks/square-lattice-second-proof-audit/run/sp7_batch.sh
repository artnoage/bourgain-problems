#!/bin/bash
# lifted segments to ideal points for the r = 16 coins near special coin 7 (eps 0.2) without a fold in 200 random shots
cd "$(dirname "$0")/.."
rm -f run/sp7_batch.done
job() { c=$1; COIN="$(python3 code/coinstr.py 77 7 0.2 $c)" PRINTC=1 timeout 3000 ./code/seg4 1 1 i 3 16 > run/seg4_sp7_0.2_coin$c.txt 2>&1; python3 code/nearfold.py run/seg4_sp7_0.2_coin$c.txt > run/near_sp7_0.2_coin$c.txt 2>&1; }
export -f job
seq 0 24 | xargs -P 5 -I{} bash -c 'job {}'
echo done > run/sp7_batch.done
