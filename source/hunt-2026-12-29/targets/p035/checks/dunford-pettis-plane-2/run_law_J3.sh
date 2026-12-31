export OMP_NUM_THREADS=1
export KAPPA=0.8
python3 law_J.py 192 0.3 4 0.37 1.0 15.0 2e-3 6e-3 1.0 2 2 > out_law_J_h192.txt 2>&1 &
python3 law_J.py 256 0.3 4 0.37 1.0 15.0 2e-3 6e-3 1.0 2 2 > out_law_J_h256.txt 2>&1 &
python3 law_J.py 192 0.3 1 0.37 1.0 15.0 2e-3 6e-3 1.0 1 1 > out_law_J_i192.txt 2>&1 &
wait
