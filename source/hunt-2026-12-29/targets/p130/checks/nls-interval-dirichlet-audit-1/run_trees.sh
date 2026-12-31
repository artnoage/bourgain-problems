for s in 101 102 103; do ./treesL $s 100000000 0 > out_treesL_m0_$s.txt & done
for s in 201 202 203; do ./treesL $s 120000000 1 > out_treesL_m1_$s.txt & done
wait; echo done > out_treesL_done.txt
