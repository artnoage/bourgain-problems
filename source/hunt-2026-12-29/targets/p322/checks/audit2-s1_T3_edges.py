"""Second object, (T3) and Theorem 2(a) where one letter is NOT elliptic (2-|lam| < |E| < 2+|lam|):
N'(E) from the formula in (T3) (density of sigma_E on a grid) against a difference quotient of N from Lemma 2.
Evidence only."""
import numpy as np
from common import Law, PI

def deriv_formula(lam, E, M=2 ** 17, m=2 ** 14):
    """1/2 sum_v int F_E(t) F_E(E-v-t) dt, written with u = angle: t = tan x, x ~ nu_E, dt F_E(t) = nu_E(dx).
    N'(E) = 1/2 sum_v int nu_E(dx) F_E(E-v-tan x), F_E(s) = f_E(arctan s)/(1+s^2)."""
    L = Law(lam, E, M=M)
    # nu_E = S_* sigma_E ; Phi(x)=nu_E((-pi/2,x])
    xe = np.linspace(-PI / 2, PI / 2, m + 1)
    Ph = L.Phi(xe)
    w = np.diff(Ph)                      # nu-mass of cells
    f = w / (PI / m)                     # cell averages of f_E
    xc = 0.5 * (xe[1:] + xe[:-1])
    tot = 0.0
    for v in (lam, -lam):
        s = E - v - np.tan(xc)
        a = np.arctan(s)
        i = np.minimum(((a + PI / 2) / (PI / m)).astype(int), m - 1)
        tot += 0.5 * np.sum(w * f[i] / (1 + s * s))
    return tot, f.min(), (f < 1e-6).mean()

for lam, Es in ((0.1, (1.5, 1.85, 1.92, 1.95, 2.0, 2.03, 2.05, 2.07, 2.08)), (0.25, (1.5, 1.8, 1.9, 2.0, 2.1, 2.15, 2.2))):
    for E in Es:
        d, fmin, frac = deriv_formula(lam, E)
        hh = 2e-3
        q = (Law(lam, E + hh, M=2 ** 17).N()[0] - Law(lam, E - hh, M=2 ** 17).N()[0]) / (2 * hh)
        tr = (abs(E) + abs(lam))
        print(f"lam={lam} E={E}: larger |trace| of a letter={tr:.3f} ({'hyperbolic' if tr>2 else 'elliptic'}); N'(formula)={d:.6f}  difference quotient={q:.6f}; min cell density={fmin:.3e}; cells with density<1e-6: {frac:.4f}", flush=True)
