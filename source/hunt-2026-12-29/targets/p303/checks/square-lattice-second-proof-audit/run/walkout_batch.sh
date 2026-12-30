#!/bin/bash
# special 7, eps 0.02: the five coins without an integer pattern; walk away from the walls inside U_0, then segments to ideal points, then the 256 bit check
cd "$(dirname "$0")/.."
rm -f run/walkout.done
job() { c=$1; python3 code/walkout.py 77 7 0.02 $c 300 > run/walkout_sp7_0.02_coin$c.txt 2> run/walkout_sp7_0.02_coin$c.log
 COIN="$(cat run/walkout_sp7_0.02_coin$c.txt)" PRINTC=1 timeout 3000 ./code/seg4f 1 1 i 4 16 > run/seg4w_sp7_0.02_coin$c.txt 2>&1
 python3 code/nearfold.py run/seg4w_sp7_0.02_coin$c.txt > run/nearw_sp7_0.02_coin$c.txt 2>&1; }
export -f job
printf "%s\n" 0 1 7 20 21 | xargs -P 5 -I{} bash -c 'job {}'
echo done > run/walkout.done
