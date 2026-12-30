"""Test 10c: the bracket in F1: shifted eigenfunctions are approximate eigenfunctions; for every a there is b near the same place with |e_a-e_b| small.
For h(x), h(x+eta): for each a (centre |n_a|<=1000) the b with |n_b-n_a|<=W and smallest |e_a-e_b|."""
import numpy as np
from scipy.linalg import eigh_tridiagonal
from common import *
R = 1500
n = np.arange(-R, R + 1)
for pot in (POT_AMO, POT_B):
    x = 0.31830988618
    def eig(x):
        ev, U = eigh_tridiagonal(pot.v(x + n * OMEGA), np.ones(2 * R))
        return ev, U, n[np.argmax(np.abs(U), axis=0)]
    e1, U1, c1 = eig(x)
    for eta in (1e-3, 1e-4, 1e-5):
        e2, U2, c2 = eig(x + eta)
        O = (U1.T @ U2) ** 2
        ia = np.where(np.abs(c1) <= 1000)[0]
        d = []
        mass = []
        dist = []
        for a in ia:
            w = np.abs(e2 - e1[a]) <= np.sqrt(eta)
            mass.append(O[a][w].sum())
            b = np.argmax(np.where(w, O[a], -1))
            d.append(abs(e2[b] - e1[a]))
            dist.append(abs(c2[b] - c1[a]))
        print(pot.name, "eta=%.0e: min spectral mass within eta^(1/2) of e_a: %.6f; for the b with the largest overlap: max |e_a-e_b| = %.2e, max |n_a-n_b| = %d" % (eta, min(mass), max(d), max(dist)), flush=True)
