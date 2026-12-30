export OMP_NUM_THREADS=1
python3 pick.py > ../log/pick.txt; python3 nonreal_on.py $(cat ../log/pick.txt) > ../log/nonreal_on.txt 2>&1; echo done >> ../log/nonreal_on.txt
