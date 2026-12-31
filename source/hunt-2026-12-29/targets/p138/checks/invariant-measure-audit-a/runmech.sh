#!/bin/bash
./mechanism_long 0.002 6 1 20000 0.7 0.1 8 8 16 32 > mechlong_A0002_M6_T20000.txt 2>/dev/null
./mechanism_long 0.002 6 1 200000 0.7 0.2 8 8 16 > mechlong_A0002_M6_T200000.txt 2>/dev/null
./mechanism_long 0.0005 6 1 20000 0.7 0.1 8 8 16 32 > mechlong_A00005_M6_T20000.txt 2>/dev/null
echo done > runmech.done
