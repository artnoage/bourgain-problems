r"""Tests of Lemma 1 (both proofs), of the Pluennecke-Ruzsa exponents and of (5.2).

Finite groups Gamma = Z_{M1} x ... x Z_{Mr}; G is the dual group, all integrals are finite sums (double precision),
all set computations are exact.  Tests, not proofs.
"""
import itertools
import math
from fractions import Fraction

import numpy as np

rng = np.random.default_rng(20261231)


class Grp:
    def __init__(self, mods):
        self.mods = tuple(mods)
        self.size = int(np.prod(mods))
        self.pts = np.array(list(itertools.product(*[range(m) for m in mods])))

    def add(self, x, y):
        return tuple((a + b) % m for a, b, m in zip(x, y, self.mods))

    def neg(self, x):
        return tuple((-a) % m for a, m in zip(x, self.mods))

    def chars(self, elems):
        """matrix (g, gamma) -> gamma(g)"""
        E = np.array(elems, dtype=float) / np.array(self.mods, dtype=float)
        return np.exp(2j * np.pi * (self.pts @ E.T))


def sumset(G, A, B):
    return {G.add(a, b) for a in A for b in B}


def multi(G, A, s, t):
    """sA - tA"""
    cur = {tuple(0 for _ in G.mods)}
    nA = {G.neg(a) for a in A}
    for _ in range(s):
        cur = sumset(G, cur, A)
    for _ in range(t):
        cur = sumset(G, cur, nA)
    return cur


def sample_sets(G):
    r = len(G.mods)
    zero = tuple(0 for _ in G.mods)
    out = []
    # random sets
    for n in (2, 3, 5):
        idx = rng.choice(G.size, size=n, replace=False)
        out.append(("random", {tuple(int(v) for v in G.pts[i]) for i in idx}))
    # interval / progression in a random direction
    for n in (2, 4, 7):
        d = tuple(int(v) for v in G.pts[rng.integers(1, G.size)])
        a = tuple(int(v) for v in G.pts[rng.integers(0, G.size)])
        S, c = set(), a
        for _ in range(n):
            S.add(c)
            c = G.add(c, d)
        out.append(("progression", S))
    # two-dimensional progression
    d1 = tuple(int(v) for v in G.pts[rng.integers(1, G.size)])
    d2 = tuple(int(v) for v in G.pts[rng.integers(1, G.size)])
    S = set()
    for i in range(3):
        for j in range(3):
            c = zero
            for _ in range(i):
                c = G.add(c, d1)
            for _ in range(j):
                c = G.add(c, d2)
            S.add(c)
    out.append(("2-dim progression", S))
    out.append(("progression + point", {*list(out[4][1]), tuple(int(v) for v in G.pts[rng.integers(0, G.size)])}))
    return [(nm, sorted(S)) for nm, S in out if len(S) >= 2]


def polys(G, H, A, count=12):
    """coefficient vectors on H: random ones and structured ones"""
    out = []
    for _ in range(count):
        c = rng.normal(size=len(H)) + 1j * rng.normal(size=len(H))
        out.append(c)
    out.append(np.ones(len(H), complex))                       # Dirichlet type
    cnt = {h: 0 for h in H}
    for a in A:
        for b in A:
            cnt[G.add(a, G.neg(b))] += 1
    out.append(np.array([cnt[h] for h in H], complex))         # |P_A|^2
    # sums of translates of |P_A|^2 with random phases: many near-maximal points
    X = G.chars(H)
    for _ in range(4):
        c = np.zeros(len(H), complex)
        for _ in range(4):
            c += np.exp(2j * np.pi * rng.random()) * out[-1] * np.conj(X[rng.integers(0, G.size)])
        out.append(c)
    return out


def main():
    n_pr = n_52 = n_sets = n_q = 0
    worst_text, worst_own, worst_hs = 0.0, 0.0, 0.0
    for mods in ((101,), (128,), (2,) * 7, (3, 3, 3, 3), (4, 4, 4), (8, 9), (5, 25), (2, 60)):
        G = Grp(mods)
        for nm, A in sample_sets(G):
            n_sets += 1
            nA = len(A)
            D = Fraction(len(sumset(G, A, A)), nA)
            # Pluennecke-Ruzsa with exponent s+t
            sizes = {}
            for s in range(0, 5):
                for t in range(0, 5):
                    if s + t <= 6:
                        sizes[s, t] = len(multi(G, A, s, t))
                        assert sizes[s, t] <= D ** (s + t) * nA
                        n_pr += 1
            # (5.2): greedy maximal T in 2A-2A with disjoint tau + A
            V2 = sorted(multi(G, A, 2, 2))
            T, used = [], set()
            for u in V2:
                tr = {G.add(u, a) for a in A}
                if not (tr & used):
                    T.append(u)
                    used |= tr
            assert used <= multi(G, A, 3, 2) and len(T) <= D ** 5
            AmA = multi(G, A, 1, 1)
            assert set(V2) <= sumset(G, T, AmA)
            cur, sums = AmA, {tuple(0 for _ in mods)}
            for s in range(1, 7):
                if s > 1:
                    cur = sumset(G, cur, AmA)                  # sA - sA
                    sums = sumset(G, sums, T)                  # sums of s-1 elements of T
                assert cur <= sumset(G, sums, AmA)
                assert len(sums) <= s ** len(T)
                assert math.log(len(cur)) <= float(D ** 5) * math.log(s) + 2 * math.log(D) + math.log(nA) + 1e-9
                n_52 += 1
            # Lemma 1, text
            H = sorted(AmA)
            S = sorted(multi(G, A, 2, 1))
            if len(S) > 70 or 4 * len(S) ** 2 > 20000:
                continue
            XA, XS, XH = G.chars(A), G.chars(S), G.chars(H)
            PA, PS = XA.sum(1), XS.sum(1)
            V = np.conj(PA) * PS / nA
            Vhat = np.conj(XH).T @ V / G.size
            assert np.abs(Vhat - 1).max() < 1e-9
            assert np.abs(V).mean() <= float(D) ** 1.5 + 1e-9 and np.abs(V).max() <= len(S) + 1e-9
            r = math.log(3 * nA)
            C1 = math.e * float(D) ** 4.5
            # Lemma 1, own proof
            N = len(S)
            k = 4 * N * N
            hs = []
            while True:
                g = rng.integers(0, G.size, size=k)
                Mx = XS[g].T @ np.conj(XS[g]) / k
                e = np.linalg.norm(Mx - np.eye(N))
                hs.append(e)
                if e <= 0.5:
                    break
            worst_hs = max(worst_hs, hs[-1])
            for c in polys(G, H, A):
                q = XH @ c
                sup = np.abs(q).max()
                Lr = (np.abs(q) ** r).mean() ** (1 / r)
                worst_text = max(worst_text, sup / (C1 * Lr))
                assert sup <= C1 * Lr * (1 + 1e-9)
                worst_own = max(worst_own, sup / (math.sqrt(3 * N / nA) * np.abs(q[g]).max()))
                assert sup <= math.sqrt(3 * N / nA) * np.abs(q[g]).max() * (1 + 1e-9)
                n_q += 1
    print(f"{n_sets} sets A in 8 finite groups")
    print(f"Pluennecke-Ruzsa |sA-tA| <= D^(s+t)|A|: {n_pr} cases, no violation")
    print(f"(5.2) with a greedy maximal T, s <= 6: {n_52} cases, no violation (inclusion, number of sums, final bound)")
    print(f"Lemma 1, text: V^ = 1 on A-A, norms of V, ||q||_inf <= C_1 ||q||_r for {n_q} polynomials; largest ratio {worst_text:.4f}")
    print(f"Lemma 1, own proof: ||M-I||_HS <= 1/2 found (largest {worst_hs:.3f}); ||q||_inf <= (3|2A-A|/|A|)^(1/2) max|q(g_i)|; largest ratio {worst_own:.4f}")
    # second moment: E||M-I||^2 = N(N-1)/k exactly; small k to see it
    G = Grp((101,))
    S = sorted(multi(G, [(i,) for i in range(5)], 2, 1))
    N, k = len(S), 50
    XS = G.chars(S)
    v = []
    for _ in range(4000):
        g = rng.integers(0, G.size, size=k)
        Mx = XS[g].T @ np.conj(XS[g]) / k
        v.append(np.linalg.norm(Mx - np.eye(N)) ** 2)
    print(f"second moment: mean of ||M-I||^2 = {np.mean(v):.4f}, N(N-1)/k = {N * (N - 1) / k:.4f} (N = {N}, k = {k})")


if __name__ == "__main__":
    main()
