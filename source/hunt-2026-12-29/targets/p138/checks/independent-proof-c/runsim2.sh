#!/bin/bash
# uniformity in N: started after runsim.sh has finished
while ! grep -q '^DONE' sim.txt; do sleep 5; done
./simul 8 1 1 0.5 1.5 5000 0.01 48
./simul 8 1 1 0.5 2 5000 0.01 48
./simul 12 1 1 0.5 2 2000 0.005 48
./simul 8 1 1 0.01 2 5000 0.01 48
echo DONE2
