"""Lemma 18 numerically (evidence only).  P( min |c.E| <= eta ) for patterns
 A: (1,-1); B: (2,-1,-1); C: (1,1,-1,-1) distinct; D: (1,1), E: (1,1,1), F: (1,-2) [not needed in the paper but claimed].
Chains (d=1) and cubes in d=2.  Prints P for eta = 10^-1..10^-7 and the local slope."""
import numpy as np, sys, time
from numba import njit, prange
import os
os.environ.setdefault('OMP_NUM_THREADS', '1')

@njit(parallel=True, cache=True)
def mins(E):
    N, n = E.shape
    out = np.empty((N, 6))
    for s in prange(N):
        e = E[s]
        a = 1e9
        for i in range(n - 1):
            a = min(a, abs(e[i + 1] - e[i]))
        b = 1e9; f = 1e9; g = 1e9
        for i in range(n):
            for j in range(n):
                if i == j: continue
                g = min(g, abs(e[i] + e[j]))
                f = min(f, abs(e[i] - 2 * e[j]))
                for k in range(j + 1, n):
                    if k == i: continue
                    b = min(b, abs(2 * e[i] - e[j] - e[k]))
        c = 1e9; h = 1e9
        for i in range(n):
            for j in range(i + 1, n):
                for k in range(i + 1, n):
                    if k == j: continue
                    for l in range(k + 1, n):
                        if l == j: continue
                        x = abs(e[i] + e[j] - e[k] - e[l])
                        if x < c: c = x
                for k in range(j + 1, n):
                    h = min(h, abs(e[i] + e[j] + e[k]))
        out[s, 0] = a; out[s, 1] = b; out[s, 2] = c; out[s, 3] = g; out[s, 4] = h; out[s, 5] = f
    return out

def adj(kind, L):
    if kind == 1:
        n = L
        T = np.zeros((n, n))
        for i in range(n - 1): T[i, i + 1] = T[i + 1, i] = 1
        return T
    n = L * L
    T = np.zeros((n, n))
    for i in range(L):
        for j in range(L):
            a = i * L + j
            if i + 1 < L: T[a, a + L] = T[a + L, a] = 1
            if j + 1 < L: T[a, a + 1] = T[a + 1, a] = 1
    return T

def main():
    rng = np.random.default_rng(12345)
    names = ['(1,-1)', '(2,-1,-1)', '(1,1,-1,-1)', '(1,1)', '(1,1,1)', '(1,-2)']
    etas = 10.0 ** -np.arange(1, 8)
    cases = [(1, 6, 400000), (1, 8, 400000), (1, 12, 200000), (1, 16, 60000), (2, 2, 400000), (2, 3, 400000), (2, 4, 60000)]
    for (kind, L, N) in cases:
        T = adj(kind, L); n = T.shape[0]
        for W in (1., 5., 40., 150.):
            t0 = time.time()
            acc = []
            B = 20000
            for b in range(N // B):
                V = rng.uniform(0, W, (B, n))
                H = np.broadcast_to(T, (B, n, n)).copy()
                H[:, np.arange(n), np.arange(n)] = V
                acc.append(mins(np.linalg.eigvalsh(H)))
            m = np.concatenate(acc)
            print('d=%d side=%d n=%d W=%g samples=%d  (%.0fs)' % (kind, L, n, W, m.shape[0], time.time() - t0))
            for p in range(6):
                P = [(m[:, p] <= e).mean() for e in etas]
                print('   %-12s' % names[p], ' '.join('%.1e' % x for x in P), '  min=%.1e' % m[:, p].min())
            sys.stdout.flush()


if __name__ == '__main__':
    main()
