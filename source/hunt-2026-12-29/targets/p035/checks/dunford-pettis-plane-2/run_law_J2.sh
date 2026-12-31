export OMP_NUM_THREADS=1
export KAPPA=0.8
python3 law_J.py 128 0.5 4 0.37 1.0 15.0 2e-3 6e-3 1.0 2 2 > out_law_J_f128.txt 2>&1 &
python3 law_J.py 192 0.5 4 0.37 1.0 15.0 2e-3 6e-3 1.0 2 2 > out_law_J_f192.txt 2>&1 &
python3 law_J.py 256 0.5 4 0.37 1.0 15.0 2e-3 6e-3 1.0 2 2 > out_law_J_f256.txt 2>&1 &
python3 law_J.py 192 0.5 3 0.37 1.0 15.0 2e-3 6e-3 1.0 1 2 > out_law_J_g192.txt 2>&1 &
wait
