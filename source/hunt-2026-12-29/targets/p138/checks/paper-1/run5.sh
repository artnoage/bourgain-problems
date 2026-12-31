#!/bin/bash
# Galerkin simulations with weights which grow faster than every power (kind 1): W = exp(4((1+t)^1.5-1)/1.5), t = log<n>
# arguments of t3_sim: N M A b c T dt seed samples kind
(./t3_sim 8 4 1e-3 1 1 200000 0.02 1 6 1 > o5_N8_A1e-3_defoc.txt) &
(./t3_sim 8 4 1e-3 -1 1 200000 0.02 1 6 1 > o5_N8_A1e-3_foc.txt) &
(./t3_sim 16 4 1e-3 1 1 20000 0.005 1 6 1 > o5_N16_A1e-3_defoc.txt) &
(./t3_sim 16 4 1e-3 -1 1 20000 0.005 1 6 1 > o5_N16_A1e-3_foc.txt) &
(./t3_sim 32 4 1e-3 1 1 2000 0.0012 1 6 1 > o5_N32_A1e-3_defoc.txt) &
(./t3_sim 32 4 1e-3 -1 1 2000 0.0012 1 6 1 > o5_N32_A1e-3_foc.txt) &
(./t3_sim 16 4 1e-4 1 1 20000 0.005 1 6 1 > o5_N16_A1e-4_defoc.txt) &
wait
echo done > o5_done.txt
