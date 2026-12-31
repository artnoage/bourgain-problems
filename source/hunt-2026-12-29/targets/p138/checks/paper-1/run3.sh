#!/bin/bash
(./t3_sim 8 4 1e-3 1 1 200000 0.02 1 6 > o3_N8_A1e-3.txt) &
(./t3_sim 8 4 1e-4 1 1 200000 0.02 1 6 > o3_N8_A1e-4.txt) &
(./t3_sim 16 4 1e-3 1 1 20000 0.005 1 6 > o3_N16_A1e-3.txt) &
(./t3_sim 16 4 1e-4 1 1 20000 0.005 1 6 > o3_N16_A1e-4.txt) &
(./t3_sim 32 4 1e-3 1 1 2000 0.0012 1 6 > o3_N32_A1e-3.txt) &
(./t3_sim 32 4 1e-4 1 1 2000 0.0012 1 6 > o3_N32_A1e-4.txt) &
wait
echo done > o3_done.txt
