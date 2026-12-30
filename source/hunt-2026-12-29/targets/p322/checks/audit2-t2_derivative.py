"""(2.3) by quadrature, and formula (0.2) for N'(E) against difference quotients of N."""
import numpy as np
from common import *

M = 2 ** 19
q = (np.arange(2_000_000) + .5) / 2_000_000


def G(L, x):
    """P(tan X <= x), X~nu"""
    return L.Phi(np.arctan(x))


for lam, a, b in [(1.3, -0.6, -0.5), (1.3, 0.9, 1.4), (0.4, 0.9, 1.4), (0.25, 0.137, 0.2)]:
    La, Lb = Law(lam, a, M=M), Law(lam, b, M=M)
    dN = Lb.N()[0] - La.N()[0]
    tb = Lb.tan_quantile_sample(q)
    p = np.mean([G(La, b - v - tb) - G(La, a - v - tb) for v in (lam, -lam)])
    print(f"lambda={lam} a={a} b={b}: N(b)-N(a)={dN:.8f}  (2.3) by quadrature={p:.8f}")

print()
# (0.2): N'(E) = 1/2 sum_v int f(t) f(tau_{E-v}(t)) |tau'|... in the variable x=tan t:
# F_E(x)=density of tan X = f(arctan x)/(1+x^2);  N'(E)=1/2 sum_v int F_E(x)F_E(E-v-x)dx
for lam, E in [(0.25, 0.137), (0.25, 0.9), (0.4, 0.9), (0.3, -1.2)]:
    L0 = Law(lam, E, M=M)
    for w in (2 ** 6, 2 ** 8, 2 ** 10):
        # density of tan X with X=pi/2-Y; use density of Y averaged over w grid cells
        h = L0.h
        dens = (h[w:] - h[:-w]) / (w * PI / M)      # density of Y at midpoints
        ymid = 0.5 * (L0.x[w:] + L0.x[:-w])
        l2 = np.sum(dens ** 2) * PI / M

        def f_of_X(X):
            Y = np.mod(PI / 2 - X, PI)
            return np.interp(Y, ymid, dens)
        # E over X~nu of F_E(E-v-tan X)
        y = np.interp(q, L0.h, L0.x)
        tx = 1 / np.tan(y)
        val = 0
        for v in (lam, -lam):
            z = E - v - tx
            val += 0.5 * np.mean(f_of_X(np.arctan(z)) / (1 + z * z))
        print(f"lambda={lam} E={E} smoothing {w*PI/M:.1e}: ||f||_2^2={l2:.5f}  (0.2)={val:.6f}")
    for hh in (4e-2, 1e-2, 2.5e-3):
        Np = Law(lam, E + hh, M=M).N()[0]
        Nm = Law(lam, E - hh, M=M).N()[0]
        N0 = L0.N()[0]
        print(f"     quotients h={hh}: right {(Np-N0)/hh:.6f}  left {(N0-Nm)/hh:.6f}")
