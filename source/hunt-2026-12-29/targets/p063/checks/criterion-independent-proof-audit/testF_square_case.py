"""
Test F: alpha(y) = y^2 on E = [1/4,1/3] with smaller periods and more phases (floating point, no proof).
S = {u : frac(phi(u)/p) < 1/2}, phi = u, e^u, e^{-3u}, sqrt(u + 1/4) (the inverse branch: sqrt(beta(y)+1/4) = 1/2 - y), u^2.
Reported: max over s in (0, 2p] of |{z : |m_S(z,s) - m_S(z,0)| > c|E|}| / |E| for c = 0.1.
As a control the same table for alpha(y) = 2y on the same E (there (K) is false and the first column of phases must not decay).
"""
import numpy as np

from testC_criterion import Case, lin, measure, periodic_set, sq

lo, hi = -0.2499, 0.4                       # contains beta(E) = [-2/9,-3/16] and beta(E) + z, |z| <= 1/12 + small
phases = {
    "u": (lambda u: u, lambda v: v),
    "e^u": (np.exp, np.log),
    "e^-3u": (lambda u: -np.exp(-3 * u), lambda v: -np.log(-v) / 3),
    "sqrt": (lambda u: np.sqrt(u + 0.25), lambda v: v * v - 0.25),
}


def pset(phi, inv, p):
    k = np.arange(np.floor(phi(lo) / p) + 1, np.ceil(phi(hi) / p) - 1)
    c, d = inv(k * p), inv(k * p + p / 2)
    return c, d


ctrl = lin(2.0, 0.25, 1 / 3)                # beta(y) = y: values in [1/4,1/3] + z
ps = [0.01, 0.003, 0.001, 0.0003, 0.0001]
print("case".ljust(10), "phi".ljust(7), *[f"p={p}".rjust(10) for p in ps])
for case in (sq, ctrl):
    for nm, (phi, inv) in phases.items():
        row = []
        for p in ps:
            S = pset(phi, inv, p)
            row.append(max(measure(case, S, q * p, 0.1, nz=1501)[0] for q in (0.25, 0.5, 1.0, 2.0)))
        print(case.name.ljust(10), nm.ljust(7), *[f"{r:10.4f}" for r in row], flush=True)
