#!/bin/bash
# Runs all tests one after the other (single thread, low priority, each run limited to 119 s) and saves the output in out/.
cd "$(dirname "$0")" || exit 1
mkdir -p out
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
run() { # name, command...
  local name=$1; shift
  { echo "\$ $*"; timeout 119 nice -n 10 "$@" 2>&1; echo "exit code $?"; } > "out/$name.txt"
  echo "$name done: $(tail -n 1 "out/$name.txt")"
}
run t1 python3 t1_closing.py
run t2 python3 t2_tiles.py
run t4 python3 t4_blocks.py
run t6 python3 t6_lemma33.py
for p in "1e-2 1e-6" "1e-4 1e-8" "1e-6 1e-10" "1e-8 1e-12" "1e-4 1e-14" "1e-2 1e-14"; do
  set -- $p
  run "t3_climb_S0_$1_s1_$2" python3 t3_climb.py "$1" "$2" 60 11
done
run t5_selftest python3 t5_selftest.py
run t5_seed1 python3 t5_fast.py 1 95 1e-3,1e-5
run t5_seed2 python3 t5_fast.py 2 95 1e-7
run t5_seed3 python3 t5_fast.py 3 95 1e-5
run t7 python3 t7_elines.py
run t8 python3 t8_group.py
run t9 python3 t9_cluster.py
echo ALL DONE
