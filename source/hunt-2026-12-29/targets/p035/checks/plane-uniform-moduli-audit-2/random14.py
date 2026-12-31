"""Random search (no proof) for large values of M/eps_1 in Proposition 14, Gaussian xi: random atomic-like measures (masses 1..1e-10,
random Cantor-like or random centres), random vector-valued h with |h'| <= 1 built from random signs on dyadic intervals."""
import sys, time, math
import numpy as np
from law import *
from test_law import bumps

def eps1(A): return 2*(A*math.exp(-A*A/2)/math.sqrt(2*math.pi)+0.5*math.erfc(A/2**.5))

def random_h(Ny, nu, rng):
    """h' = piecewise constant unit vectors of mixed scales, made mean zero, |h'|<=1"""
    d = np.zeros((nu, Ny)); lev = rng.integers(1, 9, size=nu)
    kind = rng.integers(0, 3)
    if kind == 0:                 # one direction per dyadic frequency, random phases
        y = np.arange(Ny) / Ny
        for i in range(nu): d[i] = np.sign(np.sin(2*np.pi*(2**lev[i]*y + rng.random()))+1e-12)
        d /= math.sqrt(nu)
    elif kind == 1:               # random unit vectors on dyadic intervals of one level
        L = 2 ** rng.integers(2, 8); v = rng.standard_normal((nu, L)); v /= np.linalg.norm(v, axis=0); d = np.repeat(v, Ny // L, axis=1)
    else:                         # martingale-like: sum of random signs of many levels, normalised to the sphere
        for i in range(nu):
            for l in range(1, 9): d[i] += rng.standard_normal() * np.repeat(rng.choice([-1., 1.], 2**l), Ny // 2**l)
        d /= np.maximum(np.linalg.norm(d, axis=0), 1e-9)
    d -= d.mean(axis=1, keepdims=True); d /= max(1.0, np.linalg.norm(d, axis=0).max())
    h = np.concatenate([np.zeros((nu, 1)), np.cumsum(d, axis=1)[:, :-1]], axis=1) / Ny
    return h, kind

if __name__ == '__main__':
    t0 = time.time(); Ny = 1024; dy = 1.0 / Ny; A = 2.0; K1 = 6.0; kap = 0.05
    nconf = int(sys.argv[1]); rng = np.random.default_rng(int(sys.argv[2])); worst = []
    for c in range(nconf):
        k = rng.integers(1, 9); cen = rng.random(k) if rng.random() < .5 else (rng.random() + np.cumsum(4.0 ** (-rng.integers(0, 4, size=k)) * .5)) % 1
        m = 10.0 ** (-10 * rng.random(k)); m /= m.max(); bg = 10.0 ** (-rng.uniform(3, 13))
        lam0 = bumps(Ny, cen, m, 0.003, bg); nu = int(rng.integers(1, 7)); h0, kind = random_h(Ny, nu, rng)
        xi = rng.standard_normal((1200, nu)); w = np.full(1200, 1 / 1200)
        n0 = math.log(1e-8); sg = make_sgrid(math.log(1e-12), 1.0, 0.05); ng = np.log(sg)
        k1 = np.searchsorted(ng, n0 - 3 - 1e-9); k0 = np.searchsorted(ng, n0 - 1e-9)
        V, LAM, AL, GG, QB, XX = forward(lam0, h0, sg, dy, 24.0, k1); geo = geometry(V, sg, dy); lh = .5 * (geo['l'] + np.roll(geo['l'], -1, 1))
        Eu, Eu2, maxu, res = law(V, LAM, AL, GG, QB, sg, dy, xi, w, A, K1, kap, k0, 10)
        r = np.nanmax(cell_average(Eu, lh, ng, dy)[k0:]) / eps1(A)
        worst.append((r, c, k, nu, kind, maxu.max() / A, res.max(), bg))
    worst.sort(reverse=True)
    print('%d configurations, A=%.1f: largest M/E[z^2;|z|>A]: %s' % (nconf, A, ', '.join('%.4f' % x[0] for x in worst[:8])))
    print('largest |u|/A: %.2f; largest Newton residual %.1e; time %.0f' % (max(x[5] for x in worst), max(x[6] for x in worst), time.time() - t0))
    for x in worst[:4]: print('   ', x)
