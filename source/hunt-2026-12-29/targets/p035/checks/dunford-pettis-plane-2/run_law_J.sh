export OMP_NUM_THREADS=1
python3 law_J.py 96 0.6 1 0.37 1.0 20.0 2e-3 2e-3 1.0 1 1 > out_law_J_a.txt 2>&1 &
python3 law_J.py 96 0.6 2 0.37 1.0 20.0 2e-3 2e-3 1.0 2 1 > out_law_J_b.txt 2>&1 &
python3 law_J.py 128 0.6 2 0.37 1.0 20.0 2e-3 2e-3 1.0 2 1 > out_law_J_b128.txt 2>&1 &
python3 law_J.py 96 0.4 3 0.37 1.0 15.0 2e-3 2e-3 1.0 1 2 > out_law_J_c.txt 2>&1 &
python3 law_J.py 96 0.4 4 0.37 1.0 15.0 2e-3 2e-3 1.0 2 2 > out_law_J_d.txt 2>&1 &
python3 law_J.py 96 0.4 4 0.37 1.0 15.0 2e-3 2e-3 1.0 1 0 > out_law_J_e.txt 2>&1 &
wait
