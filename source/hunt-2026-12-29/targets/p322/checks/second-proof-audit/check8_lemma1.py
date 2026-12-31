"""Lemma 1, Step 1: the entropy identity -2 gamma = (1/2) sum_v int log(g_v/f) dnu, and gamma > 0, with a numerically computed density
(transfer operator on a fine grid), at the edge and inside.  lambda = 0.1."""
import numpy as np
lam = 0.1
def run(E, G=200001, it=6000):
    th = np.linspace(0, np.pi, G)
    def shear(t, s):
        k = np.floor(t / np.pi); x = t - np.pi * k
        r = np.where((x <= 0) | (x >= np.pi), x, np.arctan2(np.sin(x), np.cos(x) + s * np.sin(x)))
        return r + np.pi * k
    pre = {v: shear(th, -(E - lam * v)) - np.pi / 2 for v in (1, -1)}    # lifts of A_v^{-1}
    F = th / np.pi
    cdf = lambda F, t: np.floor(t / np.pi) + np.interp(t - np.pi * np.floor(t / np.pi), th, F)
    for _ in range(it):
        N = 0.5 * (cdf(F, pre[1]) + cdf(F, pre[-1])) - cdf(F, np.array([-np.pi / 2]))[0]
        N[0], N[-1] = 0, 1
        if np.max(abs(N - F)) < 1e-10: F = N; break
        F = N
    mid = 0.5 * (th[1:] + th[:-1]); m = np.diff(F); h = th[1] - th[0]
    # smooth density on cells of 100 grid points
    c = 100; M = m[: len(m) // c * c].reshape(-1, c).sum(1); X = mid[: len(m) // c * c].reshape(-1, c).mean(1); f = M / (c * h)
    A = lambda v, t: np.hypot((E - lam * v) * np.cos(t) - np.sin(t), np.cos(t))
    gam = 0.5 * sum(np.sum(m * np.log(A(v, mid))) for v in (1, -1))
    fi = lambda t: np.interp(np.mod(t, np.pi), X, f)
    s = 0
    for v in (1, -1):
        im = np.arctan2(np.cos(X), (E - lam * v) * np.cos(X) - np.sin(X))
        g = fi(im) / A(v, X) ** 2
        ok = (M > 1e-7) & (g > 0)
        s += 0.5 * np.sum(M[ok] * np.log(g[ok] / f[ok]))
    return gam, s, np.sum(f**4) * c * h
for E in (2.1, 2.05, 1.95, 1.0, 0.0):
    g, s, l4 = run(E)
    print("E=%.2f gamma=%.6f  -2gamma=%.6f  entropy side=%.6f  ||f||_4=%.3f" % (E, g, -2 * g, s, l4 ** 0.25))
