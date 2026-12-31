export OMP_NUM_THREADS=1
python3 multiscale.py 4 10 1.0 0.4 20 1.0 > out_multi_a.txt 2>&1 &
python3 multiscale.py 8 7 1.0 0.4 20 1.0 > out_multi_b.txt 2>&1 &
python3 multiscale.py 16 5 1.0 0.4 20 1.0 > out_multi_c.txt 2>&1 &
wait
