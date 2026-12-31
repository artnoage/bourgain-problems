#!/bin/bash
# all runs of sim_split4; output in sim_split4-output.txt
rm -f sim_split4-output.txt
{
echo "A 64 2.5e-4 2 0.08"; echo "A 64 2.5e-4 2 0.04"; echo "A 64 2.5e-4 2 0.02"; echo "A 64 2.5e-4 2 0.01"; echo "A 64 2.5e-4 2 0 0.01"
echo "B 32 1e-3 2 0.04"; echo "B 32 1e-3 2 0.02"; echo "B 32 1e-3 2 0.01"; echo "B 32 1e-3 2 0.005"; echo "B 32 1e-3 2 0.0025"; echo "B 32 1e-3 2 0 0.0025"
echo "C 32 1e-3 2 0.04"; echo "C 32 1e-3 2 0.02"; echo "C 32 1e-3 2 0.01"; echo "C 32 1e-3 2 0.005"; echo "C 32 1e-3 2 0.0025"
} | xargs -P 7 -L 1 ./sim_split4 >> sim_split4-output.txt 2>&1
echo done >> sim_split4-output.txt
