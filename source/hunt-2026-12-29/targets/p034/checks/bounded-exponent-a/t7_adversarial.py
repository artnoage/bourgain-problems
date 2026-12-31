# Attempts to break the inequalities of Section 2 by optimisation, and exact deterministic parts of 2.5.
import numpy as np
from scipy.optimize import minimize
from solver import Group, solve, cond_exp

rng = np.random.default_rng(7)

# (A) scalar inequality in the proof of Lemma 2.1
f = np.linspace(-0.5, 0.5, 2000001)
g = f + f ** 2 / 2 + np.abs(f) ** 3 - np.where(f > -1, (1 + f) * np.log1p(f), 0)
print('(A) min over |f| <= 1/2 of f+f^2/2+|f|^3-(1+f)log(1+f):', g.min(), '; sup of (lhs-f-f^2/2)/|f|^3:',
      np.max((((1 + f) * np.log1p(f) - f - f ** 2 / 2)[np.abs(f) > 0.01]) / np.abs(f[np.abs(f) > 0.01]) ** 3))

# (B) Lemma 2.3: minimise (2D + 1/2 log sum |mu^|^4) / (delta^4 n/4) over nu, mu for a fixed quasi-independent set
print('(B) Lemma 2.3, smallest ratio rhs/lhs found by optimisation over (nu, mu):')
for ords, S in [((2, 2, 2), [(1, 0, 0), (0, 1, 0), (0, 0, 1)]), ((2, 2, 2), [(1, 0, 0)]), ((3, 3), [(1, 0), (0, 1)]), ((4, 2), [(1, 0), (0, 1)]),
                ((5,), [(1,)]), ((7,), [(1,), (3,)]), ((13,), [(1,), (3,)]), ((16,), [(1,), (2,), (4,)]), ((2, 2, 2, 2), [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)])]:
    G = Group(*ords)
    Q = [G.idx[a] for a in S]
    assert G.quasi_independent(Q), (ords, S)
    n = len(Q)
    Cc = np.conj(G.C)

    def ratio(z):
        a, b = z[:G.n], z[G.n:]
        nu = np.exp(a - a.max()); nu /= nu.sum()
        mu = np.exp(b - b.max()); mu /= mu.sum()
        de = np.min(np.abs(Cc[Q] @ nu))
        D = float(np.sum(nu * (np.log(nu) - np.log(mu))))
        return (2 * D + 0.5 * np.log(np.sum(np.abs(Cc @ mu) ** 4))) / (de ** 4 * n / 4 + 1e-12)
    best = np.inf
    for _ in range(12):
        z0 = rng.normal(size=2 * G.n) * rng.choice([0.2, 1.0, 2.0])
        r = minimize(ratio, z0, method='L-BFGS-B', bounds=[(-12, 12)] * (2 * G.n), options=dict(maxiter=400))
        best = min(best, r.fun)
    print('   ', ords, 'n =', n, ':', round(best, 4))

# (C) exact part of the fourth moment estimate and the variance identity
worst = np.inf
verr = 0.0
for ords in [(2, 2, 2), (2, 2, 2, 2), (3, 3), (4, 2), (4, 4), (5,), (6,), (8,), (12,), (6, 2), (3, 3, 3)]:
    G = Group(*ords)
    addt = np.array([[G.add(i, j) for j in range(G.n)] for i in range(G.n)])
    nz = [i for i in range(G.n) if i != G.zero]
    for _ in range(40):
        kA = rng.integers(1, len(nz) + 1)
        A = rng.choice(nz, size=kA, replace=False)
        d = np.log(G.n)
        X = np.real(G.C[A].sum(axis=0)) / (kA / d)
        for k2t in (0.05, 0.3, 1.0):
            lhs = np.log(np.mean(np.exp(k2t * (2 * X[:, None] + 2 * X[None, :] + X[addt] + X[G.sub]))))
            rhs = 2 * np.log(np.mean(np.exp(3 * k2t * X)))
            worst = min(worst, rhs - lhs)
        z, x, xp = rng.integers(0, G.n, size=3)
        P = [addt[z, x], x, addt[z, xp], xp]
        w = G.sub[x, xp]
        v = sum(X[G.sub[p, q]] for p in P for q in P)
        verr = max(verr, abs(v - (4 * d + 2 * (2 * X[z] + 2 * X[w] + X[addt[z, w]] + X[G.sub[z, w]]))))
print('(C) Cauchy-Schwarz + Young: min(rhs-lhs) =', worst, '; variance of the four-point sum: error', verr)

# (D) Lemma 2.1 and (2.5) with adversarially chosen data: M near a change of the active set, large M, xi aligned
mn = np.inf
m25 = np.inf
n_data = n_lem = skipped = 0
for ords in [(2, 2, 2), (3, 3), (4, 2), (6,), (2, 2, 2, 2)]:
    G = Group(*ords)
    nz = [i for i in range(G.n) if i != G.zero]
    for _ in range(25):
        kA = rng.integers(1, len(nz) + 1)
        A = rng.choice(nz, size=kA, replace=False)
        delta = rng.uniform(0.05, 0.9)
        M0 = 2 * (rng.normal(size=kA) + 1j * rng.normal(size=kA)) * np.sqrt(6.0 / kA)
        lo, hi = 0.0, 1.0                      # bisection for the scale at which the first constraint becomes active
        H0 = np.real(M0 @ G.C[A])
        def free(t):
            mu = np.exp(t * H0 - (t * H0).max()); mu /= mu.sum()
            return np.max(np.abs(np.delete(np.conj(G.C) @ mu, G.zero))) <= delta
        if free(1.0):
            continue
        for _ in range(60):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if free(mid) else (lo, mid)
        for t in (lo * (1 - 1e-3), lo * (1 + 1e-3), 0.5 * (lo + 1), 1.0, 3.0):
            H = t * H0
            try:
                s = solve(G, H, delta)
            except RuntimeError:
                skipped += 1
                continue
            n_data += 1
            w = s['w']
            U = G.generated(s['active'])
            rM = min(0.25, 0.5 * s['gap_inactive'])
            for _ in range(3):
                xi = rng.normal(size=kA) + 1j * rng.normal(size=kA)
                xi *= rM * rng.choice([1, 0.1]) / np.sum(np.abs(xi))
                Hx = np.real(xi @ G.C[A])
                fx = Hx - cond_exp(G, w, U, Hx.astype(complex))[0].real
                try:
                    V2 = solve(G, H + Hx, delta)['V']
                except RuntimeError:
                    skipped += 1
                    continue
                n_lem += 1
                n1 = np.sum(np.abs(xi))
                mn = min(mn, (V2 - s['V'] - w @ Hx - 0.5 * w @ fx ** 2 + 8 * n1 ** 3))
            logZ = H.max() + np.log(np.mean(np.exp(H - H.max())))
            mu = np.exp(H - logZ) / G.n
            d = np.log(G.n)
            X = np.real(G.C[A].sum(axis=0)) / (kA / d)
            om = sum(float(w @ np.abs(cond_exp(G, w, U, G.C[a])[0]) ** 2) for a in A) / kA
            DM = logZ - s['V']
            for kap in (0.2, 1.0):
                m25 = min(m25, 2 * DM + np.log(len(U)) + np.log(np.sum(np.outer(mu, mu) * np.exp(2 * kap ** 2 * X[G.sub]))) - 2 * kap ** 2 * d * om)
print('(D) data', n_data, ', cases of Lemma 2.1', n_lem, ', without certificate (skipped)', skipped)
print('(D) near a change of the active set: Lemma 2.1 min(lhs-rhs) =', mn, '; (2.5) min slack =', m25)
