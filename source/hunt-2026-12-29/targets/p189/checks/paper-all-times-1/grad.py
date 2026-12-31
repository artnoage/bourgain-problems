"""Lemma 4 / Lemma 33 numerically: for random V, minimum over all quadruples (patterns (1,1,-1,-1),(2,-1,-1)) of max_y |gradient|,
and the ratio min_quadruple max_y|grad| / gap.  d=1 chains and d=2 squares."""
import numpy as np, sys, time
from numba import njit, prange
@njit(parallel=True, cache=True)
def mingrad(E, U):
    N, n = E.shape
    out = np.empty((N, 3))
    for s in prange(N):
        p = U[s] ** 2       # p[y,k]
        a = 1e9
        for i in range(n - 1): a = min(a, E[s, i + 1] - E[s, i])
        best = 1e9; best2 = 1e9
        for i in range(n):
            for j in range(i + 1, n):
                for k in range(i + 1, n):
                    if k == j: continue
                    for l in range(k + 1, n):
                        if l == j: continue
                        m = 0.0
                        for y in range(n):
                            x = abs(p[y, i] + p[y, j] - p[y, k] - p[y, l])
                            if x > m:
                                m = x
                                if m >= best: break
                        if m < best: best = m
            for j in range(n):
                if j == i: continue
                for k in range(j + 1, n):
                    if k == i: continue
                    m = 0.0
                    for y in range(n):
                        x = abs(2 * p[y, i] - p[y, j] - p[y, k])
                        if x > m:
                            m = x
                            if m >= best2: break
                    if m < best2: best2 = m
        out[s, 0] = a; out[s, 1] = best; out[s, 2] = best2
    return out
from lemma18 import adj
rng = np.random.default_rng(77)
for (kind, L, N) in [(1, 8, 100000), (1, 12, 40000), (1, 20, 8000), (1, 30, 1500), (2, 2, 100000), (2, 3, 100000), (2, 4, 10000), (2, 5, 1500)]:
    T = adj(kind, L); n = T.shape[0]
    for W in (1., 5., 40., 150.):
        acc = []; B = 500 if n > 16 else 5000
        for b in range(max(1, N // B)):
            V = rng.uniform(0, W, (B, n))
            H = np.broadcast_to(T, (B, n, n)).copy(); H[:, np.arange(n), np.arange(n)] = V
            E, U = np.linalg.eigh(H)
            acc.append(mingrad(E, U))
        m = np.concatenate(acc)
        q = [0, 0.001, 0.01, 0.1, 0.5]
        print('d=%d side=%d n=%d W=%g N=%d' % (kind, L, n, W, m.shape[0]),
              ' min|grad| (1,1,-1,-1) quantiles 0,.001,.01,.1,.5:', ' '.join('%.1e' % x for x in np.quantile(m[:, 1], q)),
              ' (2,-1,-1):', ' '.join('%.1e' % x for x in np.quantile(m[:, 2], q)), flush=True)
