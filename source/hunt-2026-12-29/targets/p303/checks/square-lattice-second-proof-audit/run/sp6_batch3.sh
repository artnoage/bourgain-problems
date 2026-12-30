#!/bin/bash
# special 6, eps 0.02, coins 7, 13, 22: segments to corners (7.1) from the moved coins, Newton tolerance 1e-8 and 1e-7, then the 256 bit check
cd "$(dirname "$0")/.."
rm -f run/sp6_batch3.done
python3 code/walkout.py 77 6 0.02 7 300 > run/coin_sp6_0.02_coin7w3.txt 2> run/coin_sp6_0.02_coin7w3.info
cp run/coin_sp6_0.02_coin13w.txt run/coin_sp6_0.02_coin13w3.txt; cp run/coin_sp6_0.02_coin22w.txt run/coin_sp6_0.02_coin22w3.txt
job() { c=$1; tol=$2; t=sp6_0.02_coin${c}w_tol$tol
 TOL=$tol COIN="$(cat run/coin_sp6_0.02_coin${c}w3.txt)" PRINTC=1 timeout 3000 ./code/seg4f 1 1 c 8 8 > run/seg4_$t.txt 2>&1
 python3 code/nearfold.py run/seg4_$t.txt > run/near_$t.txt 2>&1; }
export -f job
for c in 7 13 22; do for tol in 1e-8 1e-7; do echo $c $tol; done; done | xargs -P 3 -L1 bash -c 'job $0 $1'
echo done > run/sp6_batch3.done
