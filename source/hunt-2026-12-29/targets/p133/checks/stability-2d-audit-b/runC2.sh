export OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4
( python3 expC.py tau1=40 L=12 h=0.01 R=400 n=2200 a=2.0 out=runs/C1.npz > runs/C1.log 2>&1 ; echo d > runs/C1.done ) &
( python3 expC.py tau1=70 L=20 h=0.0125 R=700 n=3600 a=2.0 out=runs/C2.npz > runs/C2.log 2>&1 ; echo d > runs/C2.done ) &
wait
