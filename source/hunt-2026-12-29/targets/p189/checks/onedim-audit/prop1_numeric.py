"""
1. exact: for EVERY e1 != e2, M1, M2 the potential v_1=(e1+e2-M1-M2)/2, v_j=(e1+e2)/2 (j>=2)
   gives psi_1(j)^2 = psi_2(j)^2 for all j >= 1 (so Lemma 2 has no deterministic version).
2. Proposition 1 in small boxes: min |sum k_i E_i| over 0<|k|_1<=m, centres in the inner half.
Evidence only.
"""
import itertools, math, random
import numpy as np
from flint import fmpq

random.seed(1)
print("== 1. exact degeneracy for every pair ==")
ok = 0
for _ in range(200):
    r = lambda: fmpq(random.randint(-30, 30), random.randint(1, 9))
    e1, e2, M1, M2 = r(), r(), r(), r()
    if e1 == e2:
        continue
    v = [(e1 + e2 - M1 - M2) / 2] + [(e1 + e2) / 2] * 30
    p, a = [M1, M2], [fmpq(1), fmpq(1)]
    for j in range(31):
        assert a[0] ** 2 == a[1] ** 2
        p, a = a, [(e1 - v[j]) * a[0] - p[0], (e2 - v[j]) * a[1] - p[1]]
    ok += 1
print("verified exactly for", ok, "random quadruples (e1,e2,M1,M2), 31 sites each")

rng = np.random.default_rng(11)


def inner_modes(R, B):
    N = 2 * R + 1
    H = np.diag(rng.uniform(-B, B, N)) + np.diag(np.ones(N - 1), 1) + np.diag(np.ones(N - 1), -1)
    E, U = np.linalg.eigh(H)
    x = np.argmax(np.abs(U), axis=0) - R
    return E[np.abs(x) <= R / 2]


def min_comb(E, m):
    n = len(E)
    S = {0: np.zeros(1)}
    idx = {0: [()]}
    for s in range(1, m + 1):
        combs = np.array(list(itertools.combinations_with_replacement(range(n), s)))
        S[s] = np.sort(E[combs].sum(axis=1))
    best = np.inf
    for s in range(1, m + 1):
        for t in range(0, min(s, m - s) + 1):
            if s == t:
                d = np.diff(S[s])
                best = min(best, d.min()) if len(d) else best
            else:
                pos = np.searchsorted(S[s], S[t])
                for q in (pos - 1, pos):
                    good = (q >= 0) & (q < len(S[s]))
                    if good.any():
                        best = min(best, np.abs(S[s][q[good]] - S[t][good]).min())
    return best


print("== 2. minimum over k, V uniform on [-B,B], hopping 1 ==")
for (R, ms, nS) in ((8, (2, 3, 4, 5, 6), 1500), (16, (2, 3, 4, 5), 800), (32, (2, 3, 4), 300)):
    for B in (1.0, 3.0):
        data = {m: [] for m in ms}
        for _ in range(nS):
            E = inner_modes(R, B)
            for m in ms:
                data[m].append(min_comb(E, m))
        for m in ms:
            x = np.sort(np.array(data[m]))
            med = np.median(x)
            q10, q01 = np.quantile(x, 0.1), np.quantile(x, 0.01)
            print("R=%2d B=%.0f m=%d: median %.2e, 10%% %.2e, 1%% %.2e, min %.2e | log(1/med)/(m log R)=%.2f | P(X<=k)/k at 10%%,1%%: %.2e %.2e"
                  % (R, B, m, med, q10, q01, x[0], math.log(1 / med) / (m * math.log(R)), 0.1 / q10, 0.01 / q01))
