# Alternating maximisation of LHS/RHS of (H) for signs on deeper binary/ternary trees with small spaces W_Q.
# usage: deep_max.py seed seconds
import numpy as np, sys, time, warnings
warnings.filterwarnings('ignore')
from trees import *
seed = int(sys.argv[1]); limit = float(sys.argv[2])
rng = np.random.default_rng(seed); t0 = time.time()

def full_tree(m, depth):
    ch = [[]]; level = [0]
    for d in range(depth):
        nxt = []
        for q in level:
            for _ in range(m):
                ch.append([]); ch[q].append(len(ch) - 1); nxt.append(len(ch) - 1)
        level = nxt
    return Tree(ch, [0])

best = {}
while time.time() - t0 < limit:
    m, depth = [(2, 2), (2, 3), (2, 4), (2, 5), (3, 2), (3, 3)][rng.integers(6)]
    n = int(rng.integers(3, 6))
    kind = ['haar', 'pos', 'gen'][rng.integers(3)]
    T = full_tree(m, depth); W = {}
    for q in T.inner:
        if kind == 'haar':        # kernel of the equal weights, or {0}: subsets of the (m-adic) Haar system
            if rng.random() < .5: W[q] = np.zeros((m, 0))
            else:
                u, s, vt = np.linalg.svd(np.ones((1, m))); W[q] = vt[1:].T
        elif kind == 'pos':
            W[q] = rng.uniform(.2, 1, size=(m, 1))
        else:
            W[q] = rng.normal(size=(m, 1))
    B = basis(T, W)
    f = B @ rng.normal(size=(B.shape[1], n)); f /= np.max(np.linalg.norm(f, axis=1)); last = 0; r = 0
    try:
        for k in range(8):
            t, y = best_rep(B, f); L, f2 = lhs(B, y)
            if L <= last * (1 + 1e-4): break
            last = L; f = f2 / max(1, np.max(np.linalg.norm(f2, axis=1)))
        r = L / rhs_signs(B, y)
    except Exception as e:
        continue
    key = (kind, m, depth, n)
    c, b = best.get(key, (0, 0)); best[key] = (c + 1, max(b, r))
print('seed', seed, 'seconds', round(time.time() - t0))
for key in sorted(best): print('%-5s m=%d depth=%d n=%d  runs %3d  max ratio %.4f' % (*key, *best[key]))
