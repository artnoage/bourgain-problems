# Proposition 1 of [S]: the averaged measure nu_(M) on the dual of W, for subgroups V of W and families in Z = W/V.
import numpy as np
from solver import Group, solve, cond_exp, entropy

rng = np.random.default_rng(5)
cases = [((4, 2), [(2, 0)]), ((4, 2), [(0, 1)]), ((4, 2), [(2, 1)]), ((4, 4), [(2, 0)]), ((4, 4), [(2, 2)]), ((4, 4), [(1, 2)]),
         ((8,), [(4,)]), ((8,), [(2,)]), ((9, 3), [(3, 0)]), ((9, 3), [(3, 1)]), ((12,), [(4,)]), ((12,), [(6,)]),
         ((12, 2), [(6, 0)]), ((12, 2), [(3, 1)]), ((2, 2, 2, 2), [(1, 1, 0, 0)]), ((2, 2, 2, 2), [(1, 1, 0, 0), (0, 0, 1, 1)])]
mxV = mxoff = 0.0
mn = np.inf
fam = np.inf
law = 0.0
n_cases = 0
for ords, gens in cases:
    W = Group(*ords)
    V = W.generated([W.idx[g] for g in gens])
    dual_x = range(W.n)                                    # points of the dual group, same labels
    Zhat = [x for x in dual_x if all(abs(W.C[v, x] - 1) < 1e-9 for v in V)]
    assert len(Zhat) * len(V) == W.n
    R, seen = [], set()
    for x in dual_x:                                       # representatives of the cosets of Zhat
        if x not in seen:
            R.append(x)
            seen |= {W.add(x, y) for y in Zhat}
    assert len(R) == len(V)
    # Z = W/V as characters of Zhat: representatives of W/V
    repW, seen = [], set()
    for a in range(W.n):
        if a not in seen:
            repW.append(a)
            seen |= {W.add(a, v) for v in V}
    cls = {W.add(a, v): i for i, a in enumerate(repW) for v in V}

    class Z:                                               # the group Z in the format used by the solver
        pass
    Z.n = len(Zhat)
    Z.C = W.C[np.ix_(repW, Zhat)]
    Z.zero = cls[W.zero]
    Z.neg = np.array([cls[int(W.neg[a])] for a in repW])
    Z.reps = [i for i in range(Z.n) if i != Z.zero and i <= Z.neg[i]]
    Z.real = {i: Z.neg[i] == i for i in range(Z.n)}
    off = [a for a in range(W.n) if a not in V]
    for trial in range(12):
        kA = rng.integers(1, len(off) + 1)
        A = rng.choice(off, size=kA, replace=False)
        delta = rng.choice([0.1, 0.25, 0.5])
        dZ = np.log(Z.n)
        KZ = kA / dZ
        kap = rng.choice([0.5, 1.0])
        M = kap / np.sqrt(KZ) * (rng.normal(size=kA) + 1j * rng.normal(size=kA))
        nu = np.zeros(W.n)
        avgV = 0.0
        for z in R:
            Mz = M * W.C[A, z]
            Hz = np.real(sum(m * Z.C[cls[a]] for m, a in zip(Mz, A)))
            assert np.max(np.abs(Hz - np.real(M @ W.C[np.ix_(A, [W.add(z, y) for y in Zhat])]))) < 1e-10
            s = solve(Z, Hz, delta)
            avgV += s['V'] / len(R)
            for y, p in zip(Zhat, s['w']):
                nu[W.add(z, y)] += p / len(R)
        c = np.conj(W.C) @ nu
        assert abs(nu.sum() - 1) < 1e-12
        mxV = max(mxV, max(abs(c[v]) for v in V if v != W.zero))
        mxoff = max(mxoff, max(abs(c[a]) - delta for a in off))
        mn = min(mn, float(np.real(M @ W.C[A]) @ nu) - avgV)
        n_cases += 1
print('cases', n_cases)
print('max |coefficient| on V minus 0:', mxV, '; max (|coefficient| - delta) off V:', mxoff)
print('min (Re int p_M dnu_(M) - average of V(M^zeta)):', mn)

# Fact 0: (2.5), (2.6) for families with repetitions which need not generate the group
bad = 0
m1 = m2 = np.inf
for ords in [(2, 2, 2), (3, 3), (4, 2), (6,), (2, 2, 2, 2)]:
    G = Group(*ords)
    for trial in range(60):
        kA = rng.integers(1, 3 * G.n)
        base = rng.choice([i for i in range(G.n) if i != G.zero], size=rng.integers(1, G.n), replace=True)
        A = rng.choice(base, size=kA, replace=True)
        d = np.log(G.n)
        K = kA / d
        X = np.real(G.C[A].sum(axis=0)) / K
        delta = rng.choice([0.05, 0.2, 0.5])
        M = np.sqrt(3.0 / K) * (rng.normal(size=kA) + 1j * rng.normal(size=kA))
        H = np.real(M @ G.C[A])
        s = solve(G, H, delta)
        w = s['w']
        logZ = H.max() + np.log(np.mean(np.exp(H - H.max())))
        mu = np.exp(H - logZ) / G.n
        U = G.generated(s['active'])
        om = sum(float(w @ np.abs(cond_exp(G, w, U, G.C[a])[0]) ** 2) for a in A) / kA
        DM = logZ - s['V']
        for kap in (0.3, 1.0):
            m1 = min(m1, 2 * DM + np.log(len(U)) + np.log(np.sum(np.outer(mu, mu) * np.exp(2 * kap ** 2 * X[G.sub]))) - 2 * kap ** 2 * d * om)
        if s['active']:
            S4 = np.sum(np.abs(np.conj(G.C) @ mu) ** 4)
            m2 = min(m2, 4 * delta ** -4 * np.log(G.exponent) * (2 * DM + 0.5 * np.log(S4)) - np.log(len(U)))
print('families with repetitions: min slack in (2.5)', m1, ', in (2.6)', m2)
