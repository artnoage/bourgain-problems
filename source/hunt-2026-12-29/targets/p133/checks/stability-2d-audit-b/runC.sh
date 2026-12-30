export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
( python3 expA.py 0.0375 40 0.01 full runs/f_e037_t40.npz > runs/f_e037_t40.log 2>&1 ) &
( python3 expA.py 0.01875 40 0.01 full runs/f_e018_t40.npz > runs/f_e018_t40.log 2>&1 ) &
wait
echo ALLDONE > runs/runC.done
