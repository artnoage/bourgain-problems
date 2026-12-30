# Both sides of (H) for explicit small trees (the same conditions at all nodes of a level), signs and Gaussian variables.
# Alternating maximisation of the quotient for signs from many random starts; the Gaussian right side is evaluated for the
# y found (n=2: all starts, n=3: the best starts). usage: table_H.py seed starts
import numpy as np, sys, warnings
warnings.filterwarnings('ignore')
from trees import *

def full_tree(m, depth):
    ch = [[]]; level = [0]; lev = {0: 0}
    for d in range(depth):
        nxt = []
        for q in level:
            for _ in range(m):
                ch.append([]); a = len(ch) - 1; ch[q].append(a); nxt.append(a); lev[a] = d + 1
        level = nxt
    return Tree(ch, [0]), lev

def rhs_gauss3(B, y, K=14):
    z, w = np.polynomial.legendre.leggauss(K); z = (z + 1) / 2; w = w / 2
    ph = (np.arange(2 * K) + .5) * np.pi / K
    s = 0
    for zz, ww in zip(z, w):
        r = np.sqrt(1 - zz * zz)
        s += ww * np.mean([qnorm(B, y @ np.array([r * np.cos(p), r * np.sin(p), zz]))[0] for p in ph])
    return np.sqrt(8 / np.pi) * s

A = lambda *v: np.array(v, float).T          # columns = spanning vectors
CASES = [
    # name, number of children, W as a function of the level, contains a nonzero vector >= 0 (= not of martingale type for any weights)
    ('span(1,2) on all levels', 2, lambda l: A([1, 2])),
    ('span(1,2) on even, span(1,-1) on odd levels', 2, lambda l: A([1, 2]) if l % 2 == 0 else A([1, -1])),
    ('span(1,-1) on even, span(1,2) on odd levels', 2, lambda l: A([1, -1]) if l % 2 == 0 else A([1, 2])),
    ('span(1,1,-1)', 3, lambda l: A([1, 1, -1])),
    ('span((1,2,3),(1,-1,1))', 3, lambda l: A([1, 2, 3], [1, -1, 1])),
    ('span((1,1,1),(1,-1,0))', 3, lambda l: A([1, 1, 1], [1, -1, 0])),
    ('span((1,1,1,1),(1,-1,1,-1),(1,1,-1,-1))', 4, lambda l: A([1, 1, 1, 1], [1, -1, 1, -1], [1, 1, -1, -1])),
]
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
starts = int(sys.argv[2]) if len(sys.argv) > 2 else 40
rng = np.random.default_rng(seed)
print('%-44s %5s %2s %5s | %8s %8s %8s | %8s %8s %8s' % ('W', 'depth', 'n', 'dimX', 'left', 'signs', 'quot', 'left', 'Gauss', 'quot'))
for name, m, fun in CASES:
    for depth in ([2, 3] if m <= 3 else [2]):
        T, lev = full_tree(m, depth); W = {q: fun(lev[q]) for q in T.inner}; B = basis(T, W)
        for n in [2, 3]:
            res = []
            for s in range(starts if T.N < 30 else max(8, starts // 3)):
                f = B @ rng.normal(size=(B.shape[1], n)); f /= np.max(np.linalg.norm(f, axis=1)); last = 0
                try:
                    for k in range(10):
                        t, y = best_rep(B, f); L, f2 = lhs(B, y)
                        if L <= last * (1 + 1e-5): break
                        last = L; f = f2 / max(1, np.max(np.linalg.norm(f2, axis=1)))
                    R = rhs_signs(B, y); res.append((L / R, L / R, y / R))
                except Exception:
                    continue
            res.sort(key=lambda r: -r[0])
            gs = []
            for r, L, y in (res if n == 2 else res[:3]):
                G = rhs_gauss2(B, y, 120) if n == 2 else rhs_gauss3(B, y)
                gs.append((L / G, L, G))
            g = max(gs, key=lambda t: t[0])
            print('%-44s %5d %2d %5d | %8.4f %8.4f %8.4f | %8.4f %8.4f %8.4f' % (name, depth, n, B.shape[1], res[0][1], 1.0, res[0][0], g[1], g[2], g[0]), flush=True)
