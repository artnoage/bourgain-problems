"""Test of Lemma 28.1, Step 1 of Lemma 28.3 and of the rational identity (28.8)/(28.9):
eigenvalues of H_zeta against D(s) = tr X^{(q)} = 2 cos 2 pi zeta, and counting against the translation number T(s)."""
import numpy as np
from math import pi
from exact_cocycle import *

# general v with v(x+1/2) = -v(x): three odd harmonics, not even, not odd
def v(x):
    return 0.62 * np.cos(2 * pi * x) + 0.23 * np.sin(6 * pi * x + 0.4) + 0.1 * np.cos(10 * pi * x + 1.1)

fv = {0: 0.0, 1: -2.7, -1: -3.3, 2: 2.9, -2: -2.4, 3: 3.1}
f = lambda j: fv.get(j, 2.6)
om = (np.sqrt(5) - 1) / 2
lam = 60.0
eta = 0.35 / lam ** 2
mod = Model(v, None, f, 0, om, eta, lam)

xs_ = np.linspace(0, 1, 2001)
print("max|v| =", np.abs(v(xs_)).max())
g0 = min(np.abs(f(j) - f(0) + v(xs_) - v(xs_ - j * om)).min() for j in list(range(-60, 0)) + list(range(1, 60)))
print("g0 ~", g0, " q=", f(1) + f(-1) - 2 * f(0))

p, q = 5, 8           # omega' = 0.625, omega = 0.618..
omp = p / q
t = 0.2137
W, J = 5, 4
xs = [t + i * omp for i in range(q)]

def cocycle(s):
    Nj = N_rows(mod, s, xs, omp, J, W=W, pad=3)
    u, w, X, it = fixed_point(mod, s, xs, omp, Nj)
    return u, w, X

def D_of_s(s):
    u, w, X = cocycle(s)
    P = np.eye(2)
    for i in range(q):
        P = X[i] @ P
    return np.trace(P), np.linalg.det(P), u, w, X

# eigenvalues near f(k): q of them for each zeta
def eigs(zeta):
    ev = np.linalg.eigvalsh(H_zeta(mod, t, p, q, zeta, W))
    s = lam * (ev - lam * f(0))
    return s[np.abs(ev - lam * f(0)) < g0 * lam / 2]

maxerr = 0
for zeta in (0.05, 0.13, 0.27, 0.41, 0.49, 0.77):
    s = eigs(zeta)
    ds = []
    for s0 in s:
        D, det, u, w, X = D_of_s(s0)
        ds.append(D - 2 * np.cos(2 * pi * zeta))
        maxerr = max(maxerr, abs(det - 1))
    print("zeta=%.2f" % zeta, "number of eigenvalues near f(k):", len(s), " s in [%.4f, %.4f]" % (s.min(), s.max()),
          " max |D(s_i)-2cos| = %.2e" % np.abs(ds).max())
print("max |det X^(q) - 1| =", maxerr)
u, w, X = cocycle(1.3)
print("sup|w_s| = %.3e  (1/lam = %.3e, 1/lam^2 = %.3e)" % (np.abs(w).max(), 1 / lam, 1 / lam ** 2))
