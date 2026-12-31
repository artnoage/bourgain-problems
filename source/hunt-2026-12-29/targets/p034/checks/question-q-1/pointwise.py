#!/usr/bin/env python3
"""One-step lemma of my second derivation, pointwise in x (floating point, finite groups).  Own program of the first auditor.

For ANY sequence Y (not only the greedy one), any beta, beta' > 1, any law R' on Gamma_1, R = sum_y R'(y) Q_beta(.-2y),
any m even, any t_1..t_m in Gamma_1 with x = t_1+...+t_m, coins -> x', w = x-2x':
   (P)   D(Q_beta(.-x)||R) <= E D(Q_beta'(.-x')||R') + beta E E(w) + 4 beta E E(V'),        V' ~ Q_beta',
   (P2)  E E(w) <= sum_j E(t_{2j}-t_{2j-1}) <= sum_i 2 E(t_i),
   (P3)  D(Q_beta(.-x)||Q_beta(.-z)) <= beta E(x-z),
   (P4)  log N <= max_{x in X} D(Q(.-x)||R) + H(Q) for |X| = N   (end of the proof).
All expectations over the coins are exact sums.
"""
import itertools, math, random
import numpy as np
from capacity_group import Group, theta_conv

rng = random.Random(3); nr = np.random.default_rng(3)
low = dict(P=9e9, P2=9e9, P3=9e9, P4=9e9); cnt = 0
for mod in ((9,), (12,), (31,), (2, 2, 2), (2, 2, 2, 2, 2), (3, 3), (4, 8), (2, 3, 5), (5, 5), (7, 7), (64,)):
    G = Group(mod)
    for rep in range(12):
        m0 = rng.choice((1, 2, 3, 5, 8, 14)); f = np.zeros(G.n); f[0] = 1
        for _ in range(m0):
            f = theta_conv(G, f, rng.randrange(1, G.n))
        rho = f / f[0]
        G1 = np.where(rho > 1e-250)[0]
        if len(G1) < 2 or not np.isin(G.add[np.ix_(G1, G1)], G1).all():
            continue
        E = np.full(G.n, np.inf); E[G1] = -np.log(rho[G1]); E[0] = 0
        def Q(b): return np.where(rho > 1e-250, np.exp(-b * np.where(np.isfinite(E), E, 0)), 0) / np.exp(-b * E[G1]).sum()
        def D(P, R):
            s = P > 0
            return float((P[s] * np.log(P[s] / R[s])).sum())
        for _ in range(12):
            b, bp = 1.01 + 6 * rng.random() ** 2, 1.01 + 10 * rng.random() ** 2
            Qb, Qp = Q(b), Q(bp)
            Rp = np.zeros(G.n); Rp[G1] = nr.random(len(G1)) ** rng.choice((0, 1, 4, 12)) + 1e-12; Rp /= Rp.sum()
            R = sum(Rp[y] * Qb[G.sub[:, G.dbl[y]]] for y in G1)
            EV = float((Qp[G1] * E[G1]).sum())
            m = rng.choice((2, 4, 6))
            small = G1[np.argsort(E[G1])][:max(2, min(len(G1), rng.choice((3, 6, 20))))]
            t = [int(rng.choice(list(small))) for _ in range(m)]
            x = 0
            for s in t: x = int(G.add[x, s])
            meanD = meanE = 0.0
            for coins in itertools.product((0, 1), repeat=m // 2):
                xp = 0
                for j, c in enumerate(coins): xp = int(G.add[xp, t[2 * j + c]])
                w = int(G.sub[x, G.dbl[xp]])
                meanD += D(Qp[G.sub[:, xp]], Rp) / 2 ** (m // 2); meanE += E[w] / 2 ** (m // 2)
            low["P"] = min(low["P"], meanD + b * meanE + 4 * b * EV - D(Qb[G.sub[:, x]], R))
            s1 = sum(E[G.sub[t[2 * j + 1], t[2 * j]]] for j in range(m // 2))
            low["P2"] = min(low["P2"], s1 - meanE, 2 * sum(E[s] for s in t) - s1)
            z = int(rng.choice(list(G1)))
            low["P3"] = min(low["P3"], b * E[G.sub[x, z]] - D(Qb[G.sub[:, x]], Qb[G.sub[:, z]]))
            X = rng.sample(list(G1), rng.randrange(1, len(G1) + 1))
            H = -float((Qb[G1] * np.log(Qb[G1])).sum())
            low["P4"] = min(low["P4"], max(D(Qb[G.sub[:, u]], R) for u in X) + H - math.log(len(X)))
            cnt += 1
print("cases: %d; smallest (right side - left side): %s" % (cnt, {k: float("%.3g" % v) for k, v in low.items()}))
assert min(low.values()) > -1e-9
