"""Lemma 4.1 of [M]: greedy set E, weights, extensions, means over random phases. Own test for the audit."""
import math, random, itertools
import numpy as np
from fgrp import Grp, primes
rng = np.random.default_rng(34); random.seed(34)
log = math.log
def order_mod(G, g, H):
    k = 1; x = g
    while x not in H: x = int(G.add[x, g]); k += 1
    return k
def quasi_indep(G, E):
    seen = {0: 1}
    for s in itertools.product((-1, 0, 1), repeat=len(E)):
        if any(s):
            x = 0
            for si, e in zip(s, E):
                if si == 1: x = int(G.add[x, e])
                if si == -1: x = int(G.add[x, int(G.neg[e])])
            if x == 0: return False
    return True
bad = 0; tot = 0; worst_w = 9; worst_E = 9; worst_A = 9; ext_bad = 0
for mods in [(4,4),(2,4,4),(12,2),(6,6),(8,4),(9,3),(4,4,4),(2,2,2,2,2),(3,3,3),(5,5),(12,4),(2,2,2,4),(4,2,3,3)]:
    G = Grp(mods); N = G.exp
    for _ in range(25):
        n = random.randint(1, min(G.n - 1, 24))
        A = random.sample(range(1, G.n), n)
        c = rng.exponential(size=n) ** random.choice([0.3, 1, 3])
        o = np.argsort(-c); A = [A[i] for i in o]; c = c[o]
        E = []; H = frozenset([0]); Hs = [H]
        for g in A:
            if g not in H: E.append(g); H = G.join(H, G.gen([g])); Hs.append(H)
        D = max((s + 1) / log(len(G.gen(A[:s + 1]))) for s in range(n))
        ce = np.array([c[A.index(g)] for g in E])
        tot += 1
        if not ce.sum() >= c.sum() / (D * log(N)) - 1e-9: bad += 1
        worst_w = min(worst_w, ce.sum() * D * log(N) / c.sum())
        if len(E) <= 8 and not quasi_indep(G, E): bad += 1
        # number of values at g_i of the characters of the group which agree on H_{i-1}: exactly q_i, all of the form zeta*eta
        for i, g in enumerate(E):
            Hp = Hs[i]; q = order_mod(G, g, Hp)
            ann = [x for x in range(G.n) if all(abs(G.chi[h, x] - 1) < 1e-9 for h in Hp)]
            vals = {(round(G.chi[g, x].real, 6), round(G.chi[g, x].imag, 6)) for x in ann}
            if len(vals) != q or not (q / math.pi) * math.sin(math.pi / q) >= 2 / math.pi - 1e-12: ext_bad += 1
        # Monte Carlo means of the sup norms with uniform phases
        T = 2000
        w = np.exp(2j * np.pi * rng.random((T, n)))
        nE = np.abs((w[:, :len(E)] * ce) @ G.chi[E]).max(axis=1).mean()
        nA = np.abs((w * c) @ G.chi[A]).max(axis=1).mean()
        worst_E = min(worst_E, nE / ce.sum()); worst_A = min(worst_A, nA / c.sum() * D * log(N) * math.pi / 2)
        if nE < 2 / math.pi * ce.sum() or nA < 2 / (math.pi * D * log(N)) * c.sum(): bad += 1
print("instances", tot, "violations", bad, "extension violations", ext_bad)
print("min of  D log N Sum_E|c| / Sum|c| :", worst_w)
print("min of  E||sum_E|| / Sum_E|c|      :", worst_E, "  (2/pi =", 2 / math.pi, ")")
print("min of  E||sum_A|| / (alpha Sum|c|):", worst_A, "  (must be >= 1)")
