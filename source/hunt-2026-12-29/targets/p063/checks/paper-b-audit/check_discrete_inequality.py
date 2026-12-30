"""Illustration for Lemma 3.8 (not a proof).

S = sum f(p) g(q) h(-p-q) rho(a p + q) over Z^2, unit vectors in l^2.
f^2 is the uniform distribution on a progression with M points, or f is free with max f^2 <= m.
We maximise over the other vectors by alternating maximisation.
For a different from 0, 1 the maximum stays away from 1; for a = 0 it tends to 1 (text after the lemma).
"""
import numpy as np

rng = np.random.default_rng(1)


def norm(v):
    n = np.linalg.norm(v)
    return v / n if n > 0 else v


def run(a, M, half, its=300, starts=6, free=None):
    """p in progression of M points; q in [-half, half]. a integer."""
    P = np.arange(M)
    Q = np.arange(-half, half + 1)
    pp, qq = np.meshgrid(P, Q, indexing="ij")
    s = pp + qq
    r = a * pp + qq
    so, ro = s.min(), r.min()
    s, r = s - so, r - ro
    best = 0.0
    for st in range(starts):
        f = np.ones(M) / np.sqrt(M)
        if free is not None and st % 2 == 1:  # start from a concentrated f
            f = np.full(M, np.sqrt((1 - free) / (M - 1))); f[M // 2] = np.sqrt(free)
        if st == 0:
            g = np.exp(-(Q / (0.25 * half)) ** 2)
        elif st == 1:
            g = np.zeros(len(Q)); g[half] = 1.0; g[half + 1] = 1.0
        else:
            g = rng.random(len(Q))
        g = norm(g)
        h = norm(rng.random(s.max() + 1))
        rho = norm(rng.random(r.max() + 1))
        val = 0.0
        for _ in range(its):
            W = f[:, None] * g[None, :]
            h = norm(np.bincount(s.ravel(), (W * rho[r]).ravel(), minlength=len(h)))
            rho = norm(np.bincount(r.ravel(), (W * h[s]).ravel(), minlength=len(rho)))
            g = np.einsum("p,pq->q", f, h[s] * rho[r]); val = np.linalg.norm(g); g = norm(g)
            if free is not None:
                f = np.einsum("q,pq->p", g, h[s] * rho[r])
                # maximise <f, F> under |f|_2 <= 1, f <= sqrt(free)
                F = norm(f)
                cap = np.sqrt(free)
                lo, hi = 0.0, 1e6
                for _ in range(60):
                    mid = 0.5 * (lo + hi)
                    if np.linalg.norm(np.minimum(mid * F, cap)) < 1:
                        lo = mid
                    else:
                        hi = mid
                f = np.minimum(lo * F, cap)
        best = max(best, val)
    return best


for a in (2, -1, 3, 0):
    row = [run(a, M, 60) for M in (1, 2, 3, 5, 9, 17)]
    print("a=%2d  f^2 uniform on M points, M=1,2,3,5,9,17:" % a, " ".join("%.3f" % v for v in row))
for a in (2, -1, 0):
    row = [run(a, 12, 40, free=m, starts=8) for m in (0.99, 0.9, 0.7, 0.5, 0.25)]
    print("a=%2d  max f^2 <= 0.99,0.9,0.7,0.5,0.25          :" % a, " ".join("%.3f" % v for v in row))
print("sqrt(m) for comparison                            :", " ".join("%.3f" % np.sqrt(m) for m in (0.99, 0.9, 0.7, 0.5, 0.25)))
