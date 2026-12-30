"""Test 10b: exceptional products persist for every phase shift eta > 0.
Find a phase x* at which an eigenfunction pair of h(x) changes its maximum point between the sites 0 and 1;
then for x* - eta/2 and x* + eta/2 the eigenfunctions with maximum point 0 have energies on different sides of the large gap."""
import numpy as np
from scipy.linalg import eigh_tridiagonal
from common import *

POT_A2 = Pot({1: LAM, 2: 0.1}, "A': 4cos(2pi x)+0.2cos(4pi x)", cr=0.0)
R = 200
n = np.arange(-R, R + 1)


def at_zero(pot, x):
    ev, U = eigh_tridiagonal(pot.v(x + n * OMEGA), np.ones(2 * R))
    A = np.abs(U)
    cen = n[np.argmax(A, axis=0)]
    return sorted((ev[i], A[:, i].max()) for i in np.where(cen == 0)[0])


for pot in (POT_AMO, POT_A2, POT_B):
    lo, hi = -OMEGA / 2 - 0.05, -OMEGA / 2 + 0.05
    e_lo = at_zero(pot, lo)
    e_hi = at_zero(pot, hi)
    if pot is POT_B:
        # bisection for the jump of the energy of the eigenfunction with maximum point 0
        f = lambda x: at_zero(pot, x)
        a, b = lo, hi
        # sign: energy above/below the large gap near the middle of the two values
        mid = 0.5 * (e_lo[0][0] + e_hi[-1][0])
        for _ in range(45):
            c = 0.5 * (a + b)
            v = f(c)
            if not v:
                print("no eigenfunction with maximum point 0 at", c)
                break
            if (v[0][0] > mid) == (e_lo[0][0] > mid):
                a = c
            else:
                b = c
        xs = 0.5 * (a + b)
    else:
        xs = -OMEGA / 2
    for eta in (1e-2, 1e-4, 1e-6, 1e-8):
        p, q = at_zero(pot, xs - eta / 2), at_zero(pot, xs + eta / 2)
        print(pot.name, "x*=%.10f eta=%.0e  h(x*-eta/2): %s   h(x*+eta/2): %s" % (
            xs, eta, ["%.4f (%.3f)" % t for t in p], ["%.4f (%.3f)" % t for t in q]))
