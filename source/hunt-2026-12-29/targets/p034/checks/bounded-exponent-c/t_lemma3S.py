"""[S] Lemma 3 (used in Section 4 of [S]): exact enumeration over all subsets of A, layers V < W with arbitrary W/V.
log int exp((s/K) sum Re abar) <= s^2|A|/(2K^2) + (s/K) E|C_{2s}|,  0 <= s <= K/2.   Also Fact 0's hypothesis form is only text."""
import math, random, itertools
import numpy as np
from fgrp import Grp
random.seed(3)
tot = bad = 0; worst = 9
for mods in [(4,4),(2,4),(12,),(6,6),(8,2),(9,3),(2,2,2,2),(3,3,3),(4,2,2)]:
    G = Grp(mods); subs = G.subgroups()
    for _ in range(30):
        V = random.choice([S for S in subs if len(S) < G.n]); W = random.choice([S for S in subs if V < S])
        pool = sorted(W - V); n = random.randint(1, min(9, len(pool))); A = random.sample(pool, n)
        ann = [x for x in range(G.n) if all(abs(G.chi[v, x] - 1) < 1e-9 for v in V)]   # dual of G/V; restriction to W/V has the right distribution
        re = G.chi[np.ix_(A, ann)].real
        cl = {}
        for m in range(2 ** n):
            S = [A[i] for i in range(n) if m >> i & 1]
            H = G.join(V, G.gen(S)); cl[m] = sum(a in H for a in A)
        for K in (0.5, 1.0, 3.0, 10.0):
            for fr in (0.05, 0.2, 0.5):
                s = fr * K; q = 2 * s / K
                E = sum(cl[m] * q ** bin(m).count("1") * (1 - q) ** (n - bin(m).count("1")) for m in cl)
                lhs = math.log(np.exp(s / K * re.sum(axis=0)).mean()); rhs = s * s * n / (2 * K * K) + s / K * E
                tot += 1; bad += lhs > rhs + 1e-12; worst = min(worst, rhs / lhs if lhs > 1e-12 else 9)
print("instances", tot, "violations", bad, "smallest ratio right/left", worst)
