export OMP_NUM_THREADS=1
DX=0.05 DT=0.000625 EVERY=16 SUB=16 python3 multiscale_fine.py 4 10 1.0 0.4 20 1.0 > out_multi_fine_a.txt 2>&1 &
DX=0.05 DT=0.000625 EVERY=16 SUB=16 python3 multiscale_fine.py 16 5 1.0 0.4 20 1.0 > out_multi_fine_c.txt 2>&1 &
wait
