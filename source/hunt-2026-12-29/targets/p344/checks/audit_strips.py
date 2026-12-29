"""Numerical illustration (not a proof) of Lemma 4.1(a): strips against layers in one colour.

Labels in the plane, parents = 8x8 grids of children, the group of every parent uses the children in columns 1 and 6
(any rows, fixed by the colour), D = (1, slope) with |slope| <= 0.05, so D.(g-g') >= 4/8 - 0.05 of the parent side.
Per depth j and layer omega we compute  max_beta sum{ m(A) : A in layer omega, |D.g - beta| <= 2 sides of A } / omega.
Without the layers (dividing by the full mass of the strip) the same quantity is close to 1/omega times larger for small omega.
"""
import numpy as np
rng = np.random.default_rng(344)

def cascade(J, kind, sub=5):
    x = np.zeros(1, dtype=np.int64); y = np.zeros(1, dtype=np.int64); m = np.ones(1); Q = np.ones(1)
    levels = []
    rp, rm = rng.integers(0, 8, 2)
    for j in range(J):
        k = len(m)
        levels.append((x, y, m, Q, 8.0 ** (-j)))
        # children 0,1: the group; the others: random positions, or aligned with the column of A_+ (worst case for strips)
        cx = np.empty((k, sub), dtype=np.int64); cy = np.empty((k, sub), dtype=np.int64)
        cx[:, 0], cy[:, 0], cx[:, 1], cy[:, 1] = 1, rp, 6, rm
        for t in range(2, sub):
            if kind == 'aligned':
                cx[:, t] = 1; cy[:, t] = (rp + t - 1) % 8
            else:
                cx[:, t] = rng.integers(2, 6, k); cy[:, t] = rng.integers(0, 8, k)
        if kind == 'heavy':
            wts = np.concatenate([np.full((k, 1), j + 1.0), np.ones((k, 1)), np.full((k, sub - 2), 0.05)], axis=1)
        else:
            wts = rng.random((k, sub)) ** 3 + 1e-9
        wts /= wts.sum(1, keepdims=True)
        carry = rng.random(k) < 0.9
        gsum = wts[:, 0] + wts[:, 1]
        fac = np.ones((k, sub))
        fac[:, 0] = np.where(carry, wts[:, 0] / gsum, 1); fac[:, 1] = np.where(carry, wts[:, 1] / gsum, 1)
        x = (8 * x[:, None] + cx).ravel(); y = (8 * y[:, None] + cy).ravel()
        m = (m[:, None] * wts).ravel(); Q = (Q[:, None] * fac).ravel()
    levels.append((x, y, m, Q, 8.0 ** (-J)))
    return levels

for kind in ('random', 'aligned', 'heavy'):
    best = {}
    for rep in range(3):
        lev = cascade(9, kind)
        for j, (x, y, m, Q, side) in enumerate(lev):
            lay = np.floor(-np.log2(np.maximum(Q, 1e-300)) + 1e-12).astype(int)
            for sl in (-0.05, 0.0, 0.013, 0.05):
                t = x + 0.5 + sl * (y + 0.5)                 # in units of the side of A
                o = np.argsort(t); ts, ms, ls = t[o], m[o], lay[o]
                for L in range(0, 12):
                    sel = ls == L
                    if not sel.any():
                        continue
                    a, b = ts[sel], np.concatenate([[0], np.cumsum(ms[sel])])
                    hi = np.searchsorted(a, a + 4.0, side='right')
                    v = (b[hi] - b[np.arange(len(a))]).max() * 2.0 ** L
                    best[(j, L)] = max(best.get((j, L), 0), v)
    print(kind, ': max over strips of sum m(A)/omega, per depth (max over layers):',
          [float(round(max(v for (jj, L), v in best.items() if jj == j), 2)) for j in range(10)])
