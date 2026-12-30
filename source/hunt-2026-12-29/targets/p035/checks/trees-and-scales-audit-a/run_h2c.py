"""Adversarial LP search for h=2 with the value gamma_0(2)=1/18 which the lemma allows, on binary trees and paths.
The label spaces are chosen such that no density is constant and avoids all killable atoms (a<=3).
Numerical evidence only."""
import numpy as np, time, sys
from chase_lp import search
t = time.time()
P1 = np.array([1.] * 13 + [5.]) / 18     # 13 atoms 1/18 and one atom 5/18
P2 = np.ones(18) / 18
which = sys.argv[1]
if which == 'a': jobs = [('13x1/18+5/18', P1, 'bin', 5), ('13x1/18+5/18', P1, 'bin', 6), ('13x1/18+5/18', P1, 'bin', 7)]
if which == 'b': jobs = [('18x1/18', P2, 'bin', 5), ('18x1/18', P2, 'bin', 6)]
if which == 'c': jobs = [('13x1/18+5/18', P1, 'path', 20), ('13x1/18+5/18', P1, 'path', 40), ('13x1/18+5/18', P1, 'path', 80)]
for nm, p, kind, n in jobs:
    for sd in range(2):
        try:
            b = search(kind, n, p, 2, 0.1, 1 / 18, 25, sd)
            print('h=2', nm, 'P(L)<=1/18 (allowed)', kind, n, 'seed', sd, 'K >=', round(b[0], 4), 'time', round(time.time() - t, 1), flush=True)
        except Exception as e:
            print('h=2', nm, kind, n, 'seed', sd, 'error', repr(e), flush=True)
