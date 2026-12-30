"""Fraction of bad t on lines theta + t e, for the operator without/with a small interaction (numerical illustration of (7.1)).
A site is called good here if min |(H-E)g-delta|^2 + exp(-2(gam+0.3)M)|g|^2 <= exp(-2 gam M), gam = 0.4 log(lambda_min):
the realistic analogue of the definition in 5.1 (there gamma_3 = log(lambda)/200, which is not visible at small scales).
"""
import sys
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla
from multiprocessing import Pool
from model import T_matrix, pot, GOLD


def Jr(M, gam, V, E, extra=0.3):
    T = T_matrix(M, V - E)
    kap = np.exp(-2 * (gam + extra) * M)
    n = 2 * M + 1
    m = n + 2
    d = np.zeros(m * m)
    d[(M + 1) * m + (M + 1)] = 1.0
    A = (T.T @ T).tocsc() + kap * sp.identity(n * n, format="csc")
    lu = spla.splu(A)
    g = lu.solve(T.T @ d)
    for _ in range(2):
        r = d - T @ g
        g = g + lu.solve(T.T @ r - kap * g)
    r = d - T @ g
    return float(r @ r + kap * (g @ g))


def job(a):
    M, lam, th, e, E, u, om, t = a
    gam = 0.4 * np.log(min(lam))
    U = (lambda X, Y: u * ((X == Y) * 1.0 + 0.5 * (np.abs(X - Y) == 1))) if u else None
    th2 = (th[0] + t * e[0], th[1] + t * e[1])
    J = Jr(M, gam, pot(M, (0, 0), om, th2, lam, U), E)
    return J > np.exp(-2 * gam * M)


if __name__ == "__main__":
    rng = np.random.default_rng(3)
    om = GOLD
    pool = Pool(8)
    nt = 400
    cases = []
    for lam in ((2.0, 2.0), (2.0, 3.0)):
        for E in (0.0, 0.05, 0.5, 2.0, 4.5):
            for name, th, e in (("e=(1,1),th2=th1+1/2", (0.123, 0.623), (1.0, 1.0)),
                                ("e=(1,-1),th1+th2=1/2", (0.123, 0.377), (1.0, -1.0)),
                                ("e=(1,0.37)", (0.2, 0.71), (1.0, 0.37)),
                                ("e=(1,0),th2=0", (0.2, 0.0), (1.0, 0.0))):
                cases.append((lam, E, name, th, e))
    print("fraction of bad t in [0,1]; u = 0 / u = 0.05; M = 5, 10, 20")
    for lam, E, name, th, e in cases:
        row = []
        for u in (0.0, 0.05):
            for M in (5, 10, 20):
                ts = (np.arange(nt) + rng.random(nt)) / nt
                res = pool.map(job, [(M, lam, th, e, E, u, om, t) for t in ts], chunksize=10)
                row.append(np.mean(res))
        print(lam, "E=%4.2f" % E, "%-22s" % name, " ".join("%.3f" % r for r in row[:3]), " | ", " ".join("%.3f" % r for r in row[3:]), flush=True)
