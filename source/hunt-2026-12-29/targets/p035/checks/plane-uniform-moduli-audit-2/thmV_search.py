"""Search for bad families for Theorem V (no proof): projected gradient ascent of Pi / E||sum xi_i y_i|| over phi, |phi|<=1,
for a few lines with given masses; the Gaussian sample is fixed during the ascent, the final ratio is evaluated with a new sample."""
import sys, time
import numpy as np
from thmV_examples import Lines, gauss_mean, torus_d


def ascend(L, phi, M=192, iters=60, step=0.6, seed=0):
    nu = phi.shape[2]
    rng = np.random.default_rng(seed)
    best = None
    for it in range(iters):
        xi = rng.standard_normal((M // 2, nu)); xi = np.concatenate([xi, -xi])[:M]
        xi = xi[:M // 2]                       # antithetic partners give the same norm
        Pi, inc = L.vector(phi)
        v, incx = gauss_mean(L, phi, xi, want_inc=True)
        E = v.mean()
        gE = np.einsum('kij,kn->ijn', incx, xi) / len(xi)
        g = inc / Pi - gE / E                  # d log ratio / d(phi*lam)
        g = g * L.N * L.lam.sum()              # normalise
        if best is None or Pi / E > best[0]:
            best = (Pi / E, phi.copy(), Pi / L.lam.sum())
        phi = phi + step / (1 + it / 15) * g
        n = np.linalg.norm(phi, axis=2, keepdims=True)
        phi = phi / np.maximum(n, 1.0)
    xi = np.random.default_rng(12345).standard_normal((800, nu))
    out = []
    for ph in (best[1], phi):
        Pi, _ = L.vector(ph); v = gauss_mean(L, ph, xi)
        out.append((Pi / v.mean(), Pi / L.lam.sum(), v.std() / np.sqrt(len(v)) / v.mean()))
    return max(out), phi


if __name__ == '__main__':
    t0 = time.time(); rng = np.random.default_rng(3)
    for (N, ys, lam, nu, tag) in [
        (16, [0.0], [1.0], 6, '1 line'),
        (16, [0.0, 0.06], [1.0, 1.0], 6, '2 lines, distance .06, equal masses'),
        (16, [0.0, 0.06], [1.0, 0.05], 6, '2 lines, distance .06, masses 1, .05'),
        (16, [0.0, 0.05, 0.2, 0.25], [1, 1, 1, 1], 8, '4 lines, equal masses'),
        (16, [0.0, 0.05, 0.2, 0.25], [1, 1e-1, 1e-2, 1e-1], 8, '4 lines, masses 1,.1,.01,.1'),
        (32, [0, .02, .08, .1, .32, .34, .4, .42], np.ones(8), 8, '8 lines (Cantor), equal masses'),
        (32, [0, .02, .08, .1, .32, .34, .4, .42], [1, .3, .1, .03, .5, .02, .2, .7], 8, '8 lines (Cantor), unequal masses'),
        (32, list(np.arange(16) / 32.), np.ones(16), 8, '16 lines, equidistant 1/32'),
    ]:
        L = Lines(ys, lam, N); res = []
        for rep in range(2):
            ph = rng.standard_normal((N, len(ys), nu)); ph /= np.linalg.norm(ph, axis=2, keepdims=True)
            r, _ = ascend(L, ph, seed=rep)
            res.append(r)
        print('%-42s N=%d nu=%d: ratio after ascent %s   (%.0fs)' % (tag, N, nu, '; '.join('%.3f (Pi/lam=%.3f, rel.err %.3f)' % r for r in res), time.time() - t0), flush=True)
