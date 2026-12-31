# (2.5), (2.6), the identity D(nu_2 || mu x mu) = 2 D(nu||mu) + H(cosets), the formula for omega(M), Lemma 2.3.
import numpy as np
from solver import Group, solve, cond_exp

rng = np.random.default_rng(2)
groups = [(2, 2, 2), (2, 2, 2, 2), (2, 2, 2, 2, 2), (3, 3), (3, 3, 3), (4, 2), (4, 4), (4, 2, 2), (5,), (6,), (6, 2), (12,), (9,), (8,), (7,)]
cnt = act = 0
m25 = m26 = m23 = np.inf
idmax = 0.0
tight25 = 0.0
for ords in groups:
    G = Group(*ords)
    N = G.exponent
    C = G.C
    for trial in range(40):
        nonzero = [i for i in range(G.n) if i != G.zero]
        kA = rng.integers(1, len(nonzero) + 1)
        A = rng.choice(nonzero, size=kA, replace=False)
        d = np.log(G.n)                       # Fact 0 of [S]: A need not generate the group
        K = kA / d
        X = np.real(C[A].sum(axis=0)) / K
        assert abs(X[G.zero] - d) < 1e-12
        delta = rng.choice([0.03, 0.1, 0.2, 0.4, 0.7])
        scale = rng.choice([0.5, 1.5, 3.0])
        M = scale * (rng.normal(size=kA) + 1j * rng.normal(size=kA)) * np.sqrt(4.0 / kA)
        H = np.real(M @ C[A])
        s = solve(G, H, delta)
        w = s['w']
        logZ = H.max() + np.log(np.mean(np.exp(H - H.max())))
        mu = np.exp(H - logZ) / G.n
        DM = float(np.sum(w * np.log(w / mu)))
        assert abs(DM - (logZ - s['V'])) < 1e-10          # (2.2)
        U = G.generated(s['active'])
        # omega in two ways
        om = 0
        cos = None
        for a in A:
            Ea, cos = cond_exp(G, w, U, C[a])
            om += w @ np.abs(Ea) ** 2
        om = float(om / kA)
        assert len(cos) == len(U)
        nu2 = np.zeros((G.n, G.n))
        for E in cos:
            nu2[np.ix_(E, E)] = np.outer(w[E], w[E]) / w[E].sum()
        XX = X[G.sub]
        om2 = float(np.sum(nu2 * XX) / d)
        idmax = max(idmax, abs(om - om2))
        msk = nu2 > 0
        D2 = float(np.sum(nu2[msk] * np.log(nu2[msk] / np.outer(mu, mu)[msk])))
        ent = -sum(w[E].sum() * np.log(w[E].sum()) for E in cos)
        idmax = max(idmax, abs(D2 - 2 * DM - ent))
        assert ent <= np.log(len(U)) + 1e-12
        S4 = float(np.sum(np.abs(np.conj(C) @ mu) ** 4))
        for kap in (0.1, 0.3, 0.6, 1.0, 1.7):
            lhs = 2 * kap ** 2 * d * om
            rhs = 2 * DM + np.log(len(U)) + np.log(np.sum(np.outer(mu, mu) * np.exp(2 * kap ** 2 * XX)))
            m25 = min(m25, rhs - lhs)
            if rhs > 1e-9:
                tight25 = max(tight25, lhs / rhs)
        cnt += 1
        if s['active']:
            act += 1
            for _ in range(3):
                Q = G.maximal_qi(s['active'], rng)
                n = len(Q)
                assert set(G.generated(Q)) == set(U) and len(U) <= N ** n
                m26 = min(m26, 4 * delta ** -4 * np.log(N) * (2 * DM + 0.5 * np.log(S4)) - np.log(len(U)))
        # Lemma 2.3 for arbitrary nu, mu: nu a tilt which makes some characters large
        for _ in range(5):
            m2 = rng.dirichlet(np.ones(G.n) * rng.choice([0.3, 1, 5])) + 1e-9
            m2 /= m2.sum()
            Q = G.maximal_qi(nonzero, rng)
            t = rng.choice([0.2, 0.7, 1.5])
            ph = np.exp(2j * np.pi * rng.random(len(Q)))
            n2 = m2 * np.exp(t * np.real(ph @ C[Q]))
            n2 /= n2.sum()
            cf = np.abs(np.conj(C[Q]) @ n2)
            order = np.argsort(-cf)
            S4b = float(np.sum(np.abs(np.conj(C) @ m2) ** 4))
            D = float(np.sum(n2 * np.log(n2 / m2)))
            for n in range(1, len(Q) + 1):
                de = cf[order[n - 1]]
                m23 = min(m23, 2 * D + 0.5 * np.log(S4b) - de ** 4 / 4 * n)
print('measures', cnt, 'with active characters', act)
print('identities (omega, relative entropy of nu_2): max error', idmax)
print('(2.5): min(rhs-lhs) =', m25, ' largest lhs/rhs =', tight25)
print('(2.6): min(rhs-lhs) =', m26)
print('Lemma 2.3: min(rhs-lhs) =', m23)
