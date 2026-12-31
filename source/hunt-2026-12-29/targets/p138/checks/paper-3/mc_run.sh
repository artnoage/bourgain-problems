#!/bin/bash
# Monte Carlo: fraction of random data (N=3, M=2, f=y+3y^2) whose worst relative oscillation of an action exceeds given multiples of A^{1/2}
cd "$(dirname "$0")"
run(){ A=$1; T=$2; s=$3; ./nls_fast 3 $A 2 3 $T 0.04 $s -1 | tail -1 | sed "s/^/$s /" >> mc/A$A.txt; }
export -f run
for p in "4e-3 2.5e4 200" "1e-3 2e5 200" "2.5e-4 1.6e6 200" "6.25e-5 1.28e7 80"; do set -- $p
 rm -f mc/A$1.txt; seq 1 $3 | xargs -P 8 -I{} bash -c "run $1 $2 {}"
done
echo done > mc/DONE
