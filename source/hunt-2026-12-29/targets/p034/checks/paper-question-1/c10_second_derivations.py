"""Tests of the intermediate inequalities of the second derivations in Section 4 of the report.
B1: 0 <= V(M+xi) - V(M) - int h_xi dnu_M <= |xi|_1^2/2  (V is convex with a Lipschitz gradient)
B2: sum_E nu(E) D(nu_E||mu) = D(nu||mu) + H  and  2 kappa^2 ell omega <= 2 (D + H) + log iint exp(2 kappa^2 phi) dmu dmu
B3: D(rho||m) <= 2D(nu||mu),  D(rho||dz) <= 4D + log sum |mu^|^4,  delta^4 n/2 <= D(rho||dz) for quasi-independent active characters
B4: one Hoelder step with three factors instead of (3.11)."""
import numpy as np
from lib3 import *
from c3_lib import quasi_independent

rng = np.random.default_rng(20261231)


def kl(p, q):
    k = p > 0
    return (p[k] * np.log(p[k] / q[k])).sum()


def diff_law(G, p):
    return np.bincount(G.sub.ravel(), weights=np.outer(p, p).ravel(), minlength=G.n)


rows = []
low, upp, idB2, sB2, s1, s2, s3, sH, nact, big = np.inf, np.inf, 0, np.inf, np.inf, np.inf, np.inf, np.inf, 0, 0
cases = 0
for mods, delta in [((2, 2, 2), .3), ((2, 2, 2, 2), .25), ((2,) * 5, .2), ((3, 3), .3), ((3, 3, 2), .2), ((4, 4), .25), ((6,), .3),
                    ((8,), .3), ((9, 3), .2), ((12,), .25), ((5, 5), .2), ((7,), .4)]:
    G = Grp(mods)
    nz = [k for k in range(G.n) if k != G.zero]
    for rep in range(20):
        A = sorted(int(a) for a in rng.choice(nz, size=rng.integers(2, len(nz) + 1), replace=False))
        TA = G.T[A]
        ell, K = G.ell, len(A) / G.ell
        phi = TA.real.sum(0) / K
        M = rng.choice([.5, 1., 2., 4.]) * (rng.normal(size=len(A)) + 1j * rng.normal(size=len(A))) / np.sqrt(len(A))
        h = (M @ TA).real
        nu, lo, up, lam = V(G, h, delta)
        mu = np.exp(h - h.max()); mu /= mu.sum()
        cases += 1
        for sc in (.01, .1, 1., 3.):                                            # B1
            xi = rng.normal(size=len(A)) + 1j * rng.normal(size=len(A)); xi *= sc / np.abs(xi).sum()
            hx = (xi @ TA).real
            _, l2, u2, _ = V(G, h + hx, delta)
            low = min(low, (u2 - lo - (hx * nu).sum()) / sc ** 2)
            upp = min(upp, .5 - (l2 - up - (hx * nu).sum()) / sc ** 2)
        c = np.abs(G.hat(nu))
        act = [k for k in nz if c[k] >= delta - 1e-9]
        lab, k = G.cosets(G.gen(act))
        mass = np.bincount(lab, weights=nu, minlength=k)
        H = -(mass[mass > 0] * np.log(mass[mass > 0])).sum()
        D = kl(nu, mu)
        av = sum(mass[E] * kl(np.where(lab == E, nu, 0) / mass[E], mu) for E in range(k) if mass[E] > 0)
        idB2 = max(idB2, abs(av - D - H))
        EA, _ = cond_exp(G, nu, G.gen(act), TA)
        om = (nu * np.abs(EA) ** 2).sum() / len(A)
        P = phi[G.sub]
        for kap in (.05, .2, .5, 1.):                                           # B2
            sB2 = min(sB2, 2 * (D + H) + np.log(mu @ np.exp(2 * kap ** 2 * P) @ mu) - 2 * kap ** 2 * ell * om)
        rho, m = diff_law(G, nu), diff_law(G, mu)                               # B3
        dz = np.ones(G.n) / G.n
        S4 = np.log((np.abs(G.hat(mu)) ** 4).sum())
        s1 = min(s1, 2 * D - kl(rho, m))
        s2 = min(s2, 4 * D + S4 - kl(rho, dz))
        Q = []
        for a in rng.permutation(act):
            if len(Q) < 6 and quasi_independent(G, Q + [int(a)]):
                Q.append(int(a))
        if Q:
            nact += 1; big = max(big, len(Q))
            s3 = min(s3, kl(rho, dz) / (delta ** 4 * len(Q) / 2))
        f = phi if rep % 2 else (lambda g: (g + g[G.neg]) / 2)(rng.normal(size=G.n) * rng.choice([1., 3.]))   # B4, even function
        for a in (.1, 1.):
            J = np.mean([np.mean(np.exp(a * (2 * f[z] + 2 * f + f[G.add[z]] + f[G.sub[z]]))) for z in range(G.n)])
            sH = min(sH, np.mean(np.exp(3 * a * f)) ** 2 / J)
print('cases', cases, ' with active characters', nact, ' largest quasi-independent set used', big)
print(f'B1: min of lower bound / |xi|^2 {low:.2e} (>= 0),  min of 1/2 - upper / |xi|^2 {upp:.4f} (>= 0)')
print(f'B2: identity error {idB2:.1e},  min slack {sB2:.4f} (>= 0)')
print(f'B3: min slack data processing {s1:.2e}, min slack second step {s2:.2e} (>= 0), min quotient D(rho||dz)/(delta^4 n/2) {s3:.3f} (>= 1)')
print(f'B4: min quotient right/left {sH:.6f} (>= 1)')
