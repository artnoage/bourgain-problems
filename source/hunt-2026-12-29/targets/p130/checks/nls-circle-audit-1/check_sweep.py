"""consistency of sweep.py with the direct polynomial computation in nf.py (N=2, Step 0, degrees 6 and 8)"""
import nf, sweep
from fractions import Fraction as Fr
N = 2
P = nf.nls(N, 1, Fr(1))
S = {l: c for l, c in P.items() if nf.index(l)}
F = {l: c / nf.D(l) for l, c in S.items()}
def ad(G, maxdeg=8):
    return {k: -v for k, v in nf.bracket(G, F, maxdeg).items()}
g1 = ad(P); s1 = ad(S); g2 = ad(g1); s2 = ad(s1)
bad = 0; cnt = 0
d6 = {k: g1.get(k, Fr(0)) - s1.get(k, Fr(0)) / 2 for k in set(g1) | set(s1)}
d8 = {k: (g2.get(k, Fr(0)) - s2.get(k, Fr(0)) / 3) / 2 for k in set(g2) | set(s2)}
# for N=2 the inner letters of the trees are restricted to |n|<=2: compare only monomials all of whose trees have small inner letters
import itertools
def inner_ok(lam):
    for m in (3,):
        for idx in itertools.combinations(range(len(lam)), m):
            b = [lam[i] for i in idx]; q = sum(s for _, s in b)
            if abs(q) == 1 and abs(sum(s * x for x, s in b)) > N: return False
    return True
def inner_ok5(lam):
    for idx in itertools.combinations(range(len(lam)), 3):
        b = [lam[i] for i in idx]; q = sum(s for _, s in b)
        if abs(q) != 1: continue
        n = q * sum(s * x for x, s in b)
        if abs(n) > N: return False
        rest = [lam[i] for i in range(len(lam)) if i not in idx] + [(n, q)]
        if not inner_ok(rest): return False
    return True
for d, ok in ((d6, inner_ok), (d8, inner_ok5)):
    c = 0; b = 0
    for lam, v in d.items():
        if ok(lam):
            c += 1
            if sweep.P0(tuple(sorted(lam))) != v: b += 1
    print('degree', len(next(iter(d))), 'compared', c, 'different', b)
