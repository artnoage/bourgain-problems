"""Illustration for the second derivation of Lemma 4.18 (NOT a proof).

mu, gamma, nu probability measures on Z.  Defects
   D1 = sum_a mu(a) || gamma(-a-.) - nu ||_1 ,   D2 = sum_b gamma(b) || mu(-b-.) - nu ||_1 .
If the triple (A,B,C), A+B+C=0, has nearly independent pairs, both defects are <= 2 eps.
The second derivation says: D1, D2 <= 2 eps with eps = 1/1000 forces an atom of mass >= 0.93 for mu.
Here max(D1, D2) is minimised numerically under the constraint that no atom of mu exceeds a given bound.
"""
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(5)
n = 9


def soft(x):
    e = np.exp(x - x.max())
    return e / e.sum()


def defects(mu, ga, nu):
    # supports: mu, ga on 0..n-1, nu on -(2n-2)..0 ; index c -> nu[-c]
    D1 = D2 = 0.0
    for a in range(n):
        v = np.zeros(2 * n - 1); v[a:a + n] = ga
        D1 += mu[a] * np.abs(v - nu).sum()
        v = np.zeros(2 * n - 1); v[a:a + n] = mu
        D2 += ga[a] * np.abs(v - nu).sum()
    return D1, D2


for cap in (0.5, 0.7, 0.9, 0.95, 0.99):
    best = 9.0
    for trial in range(30):
        x0 = rng.normal(scale=2.0, size=2 * n + 2 * n - 1)

        def obj(x):
            mu, ga, nu = soft(x[:n]), soft(x[n:2 * n]), soft(x[2 * n:])
            D1, D2 = defects(mu, ga, nu)
            return D1 + D2 + 50 * max(0.0, mu.max() - cap)

        r = minimize(obj, x0, method="Powell", options={"maxiter": 60, "xtol": 1e-3, "ftol": 1e-4})
        mu, ga, nu = soft(r.x[:n]), soft(r.x[n:2 * n]), soft(r.x[2 * n:])
        if mu.max() <= cap + 1e-3:
            best = min(best, sum(defects(mu, ga, nu)))
    print(f"largest atom of mu <= {cap:4.2f}:  smallest D1+D2 found = {best:.3f}")
