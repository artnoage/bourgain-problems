#!/bin/bash
# chain2 n eps T dt samples bmode vmode seed gauge
echo "== b alternating, V=0, all monomials"
./chain2 3 1e-4 5000 0.05 800 1 0 1 0
./chain2 3 1e-5 30000 0.05 800 1 0 1 0
echo "== b = 1, V = 0, all monomials"
./chain2 3 1e-4 5000 0.05 800 0 0 1 0
./chain2 3 1e-5 30000 0.05 800 0 0 1 0
echo "== b = 1, V = -1.5 b, all monomials"
./chain2 3 1e-4 5000 0.05 800 0 1 1 0
./chain2 3 1e-5 30000 0.05 800 0 1 1 0
echo "== b alternating, V = -1.5 b, all monomials"
./chain2 3 1e-4 5000 0.05 800 1 1 1 0
echo done
