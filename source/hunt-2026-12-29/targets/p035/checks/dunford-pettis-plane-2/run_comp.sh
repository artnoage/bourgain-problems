export OMP_NUM_THREADS=1
python3 comp_test.py 1 100 2,5 > out_comp_a.txt 2>&1 &
python3 comp_test.py 2 100 20 > out_comp_b.txt 2>&1 &
python3 comp_test.py 3 60 100 > out_comp_c.txt 2>&1 &
python3 comp_test.py 4 40 400 > out_comp_d.txt 2>&1 &
wait
