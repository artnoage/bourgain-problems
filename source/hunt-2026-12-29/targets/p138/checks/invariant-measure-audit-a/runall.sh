#!/bin/bash
./galerkin 0.002 6 1 200 1.0 8 8 16 32 64 128 > gal_A0002_M6_T200.txt 2>/dev/null
./galerkin 0.002 6 -1 200 1.0 8 8 16 32 64 128 > gal_A0002_M6_T200_minus.txt 2>/dev/null
./galerkin 0.002 8 1 200 1.0 8 8 16 32 64 128 > gal_A0002_M8_T200.txt 2>/dev/null
./galerkin 0.02 6 1 100 1.0 8 8 16 32 64 128 > gal_A002_M6_T100.txt 2>/dev/null
./galerkin 0.002 6 1 10 1.0 4 32 64 128 256 512 > gal_A0002_M6_T10.txt 2>/dev/null
echo done > runall.done
