export OMP_NUM_THREADS=1 SEED=2537
(time python3 jumpA.py) > ../log/jumpA_2537.txt 2>&1 && (time python3 jumpB.py 60) > ../log/jumpB_2537.txt 2>&1; echo done >> ../log/jumpB_2537.txt
