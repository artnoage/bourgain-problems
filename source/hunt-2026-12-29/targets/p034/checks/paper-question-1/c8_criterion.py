"""Lemma 8.1: (i) greedy set E is quasi-independent and sum_E |c| >= sum_A |c| / (D log N), D = max over the level sets A_s of
|A_s| / log|<A_s>|;  (ii) lower bound of the mean norm by the Riesz product, >= (1/2) sum_E |c|;
(iii) Section 9, Step 2: a subset A of A_0 with maximal ratio satisfies (1.1) for ALL subgroups U of <A> (exhaustive);
(iv) (2.5), (2.6), (2.7) on grids;  (v) the kernel k_n of Lemma 2.4: coefficients at +-gamma >= 2 - |H_{n+1}|/|H_n|."""
import itertools
import numpy as np
from lib3 import *
from c3_lib import quasi_independent, all_subgroups

rng = np.random.default_rng(5)
minE, minN, cnt = np.inf, np.inf, 0
for mods in [(2, 2, 2), (3, 3), (4, 2), (6,), (8,), (9,), (12,), (4, 4), (2, 6), (3, 3, 2), (2,) * 5]:
    G = Grp(mods)
    nz = [k for k in range(G.n) if k != G.zero]
    for rep in range(60):
        A = [int(a) for a in rng.choice(nz, size=rng.integers(1, min(len(nz), 12) + 1), replace=False)]
        c = rng.exponential(size=len(A)) ** rng.choice([.3, 1, 3]) * np.exp(1j * rng.uniform(0, 2 * np.pi, len(A)))
        if rep % 5 == 0:
            c = np.exp(1j * rng.uniform(0, 2 * np.pi, len(A)))          # ties
        o = np.argsort(-np.abs(c), kind='stable')
        A = [A[i] for i in o]
        c = c[o]
        E, H, D = [], {G.zero}, 0
        for i, a in enumerate(A):
            if a not in H:
                E.append(i)
                H = G.gen([A[j] for j in range(i + 1)])
            assert G.gen([A[j] for j in E]) == H
            D = max(D, (i + 1) / np.log(len(H)))
        assert quasi_independent(G, [A[i] for i in E])
        minE = min(minE, np.abs(c[E]).sum() * D * np.log(G.N) / np.abs(c).sum())
        om = np.exp(2j * np.pi * rng.random((400, len(A))))
        norms = np.abs((om * c) @ G.T[A]).max(1)
        minN = min(minN, norms.mean() / (np.abs(c[E]).sum() / 2))
        cnt += 1
print(f'(i),(ii): {cnt} tests, min of sum_E |c| D logN / sum_A |c| = {minE:.4f} (>= 1), min of mean norm / (sum_E|c|/2) = {minN:.3f} (>= 1)')

bad = tot = 0
for mods in [(2, 2, 2), (3, 3), (4, 2), (6,), (12,), (4, 4), (2, 2, 3), (2, 2, 2, 2), (9,), (3, 9)]:
    G = Grp(mods)
    subs = all_subgroups(G)
    nz = [k for k in range(G.n) if k != G.zero]
    for rep in range(25):
        A0 = [int(a) for a in rng.choice(nz, size=rng.integers(1, min(len(nz), 9) + 1), replace=False)]
        best, arg = -1, None
        for r in range(1, len(A0) + 1):
            for S in itertools.combinations(A0, r):
                q = r / np.log(len(G.gen(list(S))))
                if q > best + 1e-12:
                    best, arg = q, S
        W = G.gen(list(arg))
        for U in subs:
            if U <= W:
                tot += 1
                bad += len(set(arg) & U) > best * np.log(len(U)) + 1e-9
print(f'(iii): {tot} pairs (A, U), violations of (1.1): {bad}')

lam = np.linspace(-12, 12, 481)[:, None]
tau = np.linspace(-1, 1, 201)[None, :]
print('(iv): (2.5) max violation', (np.exp(lam * tau) - np.cosh(lam) - tau * np.sinh(lam)).max().clip(0),
      (np.cosh(lam) - np.exp(lam ** 2 / 2)).max().clip(0))
s = np.linspace(0, 6, 60001)
print('      (2.7) min of min(s,s^2) - s^2 + s^4/4 :', (np.minimum(s, s * s) - s * s + s ** 4 / 4).min())
f = np.linspace(-.5, .5, 100001)
print('      (1+f)log(1+f) - f - f^2/2 - |f|^3, max:', ((1 + f) * np.log1p(f) - f - f * f / 2 - np.abs(f) ** 3).max())
for n in (1, 2, 5, 20):
    z = np.abs(np.exp(2j * np.pi * rng.random((200000, n))).sum(1))
    print('      (2.6) n =', n, 'max of P(|S| >= s) / (4 exp(-s^2/2n)) =',
          round(max((z >= t).mean() / (4 * np.exp(-t * t / (2 * n))) for t in np.linspace(0, n, 60)), 4))

worst, q = np.inf, []
for mods, F in [((12,), [1, 3]), ((8, 8), [1, 9, 20]), ((5, 7), [3, 11]), ((30,), [2, 3, 5]), ((64,), [1]), ((64,), [1, 5])]:
    G = Grp(mods)
    H = {G.zero}
    for n in range(1, 40):
        H2 = set(H)
        # H_{n+1} from H_n is computed directly from the definition
        lists = [[0] * 0]
        def Hn(n):
            S = {G.zero}
            for g in F:
                T = set()
                for x in S:
                    y = x
                    for _ in range(n):
                        T.add(y)
                        y = int(G.add[y, g])
                S = T
            return S
        A, B = Hn(n), Hn(n + 1)
        for g in F:
            sh = {int(G.add[x, g]) for x in A}
            assert sh <= B and A <= B
            worst = min(worst, len(A & sh) / len(A) - (2 - len(B) / len(A)))
        q.append(len(B) / len(A))
        if len(B) == len(A):
            break
print(f'(v): min of k_n^(gamma) - (2 - |H_(n+1)|/|H_n|) = {worst:.2e} (>= 0)')
