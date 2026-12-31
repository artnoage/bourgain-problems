#!/bin/bash
while [ ! -f runall.done ]; do sleep 5; done
./galerkin 0.002 6 1 20000 0.7 8 8 16 32 > gal_long_A0002_M6_T20000.txt 2>/dev/null
./galerkin 0.02 6 1 5000 0.7 8 8 16 32 > gal_long_A002_M6_T5000.txt 2>/dev/null
echo done > runlong.done
