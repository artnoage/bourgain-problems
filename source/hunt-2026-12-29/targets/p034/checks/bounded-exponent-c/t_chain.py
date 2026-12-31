"""Chain of [M] 3.1 with (1.1), (i)-(iv), (3.1), (3.2), and the selection of [S] Lemma 2 (all subgroups enumerated)."""
import math, random, sys
from fgrp import Grp, primes
random.seed(20261231)
log = math.log
tot = 0; bad = 0; stats = {}
MODS = [(4,4),(2,4,4),(12,2),(6,6),(8,4),(9,3),(4,4,4),(8,8),(12,4),(2,2,4),(12,6),(2,2,2,4),(4,2,3,3),(16,2),(27,3),(12,12)]
def maxratio(G, subs, A0):
    best = None
    for U in subs:
        if len(U) == 1: continue
        k = len(A0 & U)
        if k == 0: continue
        r = k / log(len(U))
        if best is None or r > best[0] + 1e-12: best = (r, U)
    return best
for mods in MODS:
    G = Grp(mods); subs = G.subgroups(); N = G.exp; P = primes(N); Om = len(P)
    reps = 60 if G.n <= 64 else 25
    for _ in range(reps):
        dens = random.choice([0.05, 0.1, 0.2, 0.4, 0.7])
        A0 = frozenset(i for i in range(1, G.n) if random.random() < dens)
        if random.random() < 0.5:      # planted: union of cosets
            U = random.choice(subs)
            A0 = A0 | frozenset(int(G.add[u, random.randrange(G.n)]) for u in U for _ in range(1))
            c = random.randrange(G.n); A0 = (A0 | frozenset(int(G.add[u, c]) for u in U)) - {0}
        if not A0: continue
        K, U = maxratio(G, subs, A0); A = A0 & U; W = G.gen(A)
        assert abs(len(A) / log(len(W)) - K) < 1e-9
        # (1.1)
        for S in subs:
            if S <= W and len(S) > 1: assert len(A & S) <= K * log(len(S)) + 1e-9
        d = log(len(W)); tot += 1
        # chain
        chain = [W]; j = 0
        while len(chain[-1]) > 1:
            Wp = chain[-1]; p = P[j % Om]
            pW = frozenset(G.mul(p, i) for i in Wp)
            cand = [S for S in subs if pW <= S <= Wp]
            val = lambda S: len(A & S) - 4 * Om * K * log(len(S) / len(pW))
            m = max(val(S) for S in cand)
            Wj = random.choice([S for S in cand if val(S) > m - 1e-9])
            for S in subs:             # (ii)
                if Wj <= S <= Wp and not len(A & (S - Wj)) <= 4 * Om * K * log(len(S) / len(Wj)) + 1e-9: bad += 1
            if not log(len(Wj) / len(pW)) <= log(len(Wj)) / (4 * Om) + 1e-9: bad += 1   # (iii)
            chain.append(Wj); j += 1
            if j > 200: raise RuntimeError
        for j in range(len(chain)):    # (iv)
            t = chain[j + Om] if j + Om < len(chain) else chain[-1]
            if not log(len(t)) <= log(len(chain[j])) / 4 + 1e-9: bad += 1
        J = len(chain) - 1
        h = [log(len(chain[j - 1])) for j in range(1, J + 1)]
        if not sum(h) <= 4 / 3 * Om * d + 1e-9: bad += 1
        layers = [A & (chain[j - 1] - chain[j]) for j in range(1, J + 1)]
        if sum(map(len, layers)) != len(A): bad += 1
        if any(len(l) > K * hh + 1e-9 for l, hh in zip(layers, h)): bad += 1
        stats[(mods, J)] = stats.get((mods, J), 0) + 1
        # [S] Lemma 2: selection as in its proof
        e = Om; MN = 2 ** (e + 1) * e * math.log2(N); T = frozenset([0]); Wi = W; Wup = W; ok = False
        for i in range(1, e + 1):
            p = P[i - 1]; Wi = frozenset(G.mul(p, x) for x in Wi); Vi = G.join(Wi, T)
            assert Vi <= Wup and frozenset(G.mul(p, x) for x in Wup) <= Vi
            cand = [S for S in subs if Vi <= S <= Wup]
            val2 = lambda S: len(A & (S - Vi)) - MN * K * log(len(S) / len(Vi))
            m = max(val2(S) for S in cand); Vp = random.choice([S for S in cand if val2(S) > m - 1e-9])
            assert log(len(Vp) / len(Vi)) <= d / MN + 1e-9
            if len(A & (Wup - Vp)) >= 0.5 * len(A & Wup):
                assert len(A & (Wup - Vp)) >= 2 ** (-e) * K * d - 1e-9 and Vp != Wup
                for S in subs:
                    if Vp <= S <= Wup: assert len(A & (S - Vp)) <= MN * K * log(len(S) / len(Vp)) + 1e-9
                ok = True; break
            # lift a basis of V+/V_i
            Tn = T; cur = Vi
            for x in sorted(Vp):
                if x not in cur: Tn = G.join(Tn, G.gen([x])); cur = G.join(cur, G.gen([x]))
            T = Tn; assert cur == Vp and log(len(T)) <= i * math.log2(N) / MN * d + 1e-9
            Wup = Vp
        if not ok: bad += 1
print("instances", tot, "violations", bad)
print("chain lengths J:", {k: v for k, v in sorted(stats.items(), key=str)})
