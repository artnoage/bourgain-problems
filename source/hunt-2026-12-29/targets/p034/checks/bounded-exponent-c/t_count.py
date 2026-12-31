"""Second derivation I, step F: number of solutions r(u) of c1 h1+..+ck hk + c1' g1+..+ck' gk = u (and with three sets) in F_2-spaces
for pairs of independent sets with bounded overlap; ratio max_u r(u) / D^{n/2} should tend to 0."""
from collections import Counter
import itertools
def maxr(lists):
    c = Counter({0: 1})
    for H, k in lists:
        t = Counter()
        for tup in itertools.permutations(H, k):
            s = 0
            for v in tup: s ^= v
            t[s] += 1
        n = Counter()
        for a, x in c.items():
            for b, y in t.items(): n[a ^ b] += x * y
        c = n
    return max(c.values())
def ov(H, K): return max(Counter(a ^ b for a in H for b in K).values())
for D in (6, 10, 16, 24, 32):
    e = [1 << i for i in range(2 * D + 2)]
    H = e[:D]; P = [e[i] ^ e[i + 1] for i in range(D)]                 # path
    F = [e[D + i] for i in range(D)]; E = [e[i] ^ e[D + i] for i in range(D)]   # three sets with h+f+g=0
    Q = [e[0] ^ e[1] ^ e[2 + i] ^ e[2 + (i + 1) % (D - 2)] if i < D - 2 else e[D + i] for i in range(D)]
    row = [("path k=1", maxr([(H, 1), (P, 1)]) / D, ov(H, P)), ("path k=2", maxr([(H, 2), (P, 2)]) / D ** 2 if D <= 24 else None, ov(H, P)),
           ("quad k=2", maxr([(H, 2), (Q, 2)]) / D ** 2 if D <= 24 else None, ov(H, Q)), ("three sets 1+1+1", maxr([(H, 1), (F, 1), (E, 1)]) / D ** 1.5, max(ov(H, F), ov(H, E), ov(F, E))),
           ("large overlap k=1", maxr([(H, 1), ([h ^ e[2 * D + 1] for h in H], 1)]) / D, D)]
    print(D, " | ".join("%s: %s (ov %d)" % (n, "-" if v is None else "%.4f" % v, o) for n, v, o in row))
