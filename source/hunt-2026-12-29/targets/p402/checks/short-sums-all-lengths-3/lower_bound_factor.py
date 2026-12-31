"""Second derivation of 'The end': for w=(p,q), w0=(p0,q0) in the closed half-space, a=p-p0, and a unit vector omega with
|<a,omega>| >= kap |a|, the factor F = |a|^2-q^2+q0^2 + 2 i q <a,omega> should satisfy |F| >= c(kap) |w-w0|^2.
Search for the smallest ratio (floating point, no proof)."""
import numpy as np
rng = np.random.default_rng(1)
from scipy.optimize import minimize
def ratio(x, kap):
    A, q, q0 = np.exp(x)                      # |a|, q, q0 > 0
    F = np.hypot(A*A-q*q+q0*q0, 2*q*kap*A)
    return F/(A*A+(q-q0)**2)
for kap in (1.0, 0.5, 0.2, 0.05):
    best = 9
    for _ in range(300):
        r = minimize(ratio, rng.normal(0, 3, 3), args=(kap,), method="Nelder-Mead", options=dict(maxiter=4000, xatol=1e-10, fatol=1e-13))
        best = min(best, r.fun)
    print("kappa", kap, "min ratio", best, " ratio/kappa", best/kap)
