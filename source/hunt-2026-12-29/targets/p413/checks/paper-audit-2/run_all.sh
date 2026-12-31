#!/bin/bash
# reruns of the numerical tests quoted in AUDIT-PAPER-2.md, Section 8 (items 2, 4, 5) and Section 7.1
cd "$(dirname "$0")"
python3 comparison_functions.py > comparison_functions.txt 2>&1
python3 slopes.py > slopes.txt 2>&1
(for u in 0 3 15; do python3 crossing_determinant.py 14 6 $u 0 4; done) > crossing_determinant.txt 2>&1
(for u in 0 1 3 15; do python3 inverse_stats.py 6 20 $u 0 60 1e-3; done) > inverse_stats.txt 2>&1
echo done > run_all.status
