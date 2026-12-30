"""Test 10: the heuristic sentence of the Summary: products psi_a (phase x) x psi_b (phase x+eta) with the SAME maximum point.
How large is |e_a-e_b| ?  (tau=+1 picture after the transformation 1.4: K = h(x)-h(x+eta), line n1-n2=0.)"""
import numpy as np
from scipy.linalg import eigh_tridiagonal
from common import *


def eig(pot, x, R):
    n = np.arange(-R, R + 1)
    ev, U = eigh_tridiagonal(pot.v(x + n * OMEGA), np.ones(2 * R))
    A = np.abs(U)
    cen = n[np.argmax(A, axis=0)]
    top = A.max(axis=0)
    return ev, cen, top


R = 3000
for pot in (POT_AMO, POT_B):
    for x in (0.31830988618, 0.7071067811):
        e1, c1, t1 = eig(pot, x, R)
        for eta in (1e-2, 1e-3, 1e-4):
            e2, c2, t2 = eig(pot, x + eta, R)
            worst = []
            tot = 0
            for c in range(-R + 200, R - 199):
                a = np.where(c1 == c)[0]
                b = np.where(c2 == c)[0]
                for i in a:
                    for j in b:
                        tot += 1
                        d = abs(e1[i] - e2[j])
                        if d > 0.1:
                            worst.append((d, c, e1[i], e2[j], t1[i], t2[j]))
            multi = sum(1 for c in range(-R + 200, R - 199) if (c1 == c).sum() > 1)
            worst.sort(reverse=True)
            print(pot.name, "x=%.4f eta=%.0e: products with equal centres %d, |e_a-e_b|>0.1: %d (max %.3f); sites that are maximum point of >1 eigenfunction of h(x): %d"
                  % (x, eta, tot, len(worst), worst[0][0] if worst else 0, multi), flush=True)
            for w in worst[:3]:
                print("     |de|=%.4f centre %d  e_a=%.4f e_b=%.4f  max|psi_a|=%.3f max|psi_b|=%.3f" % w)
