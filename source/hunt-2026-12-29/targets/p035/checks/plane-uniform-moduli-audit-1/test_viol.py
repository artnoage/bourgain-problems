import numpy as np, sys, time
from numba import njit
from fd import *
from test_lemmas123 import density

@njit(cache=True)
def step_x(y, L, xo, xoo, dn, first):
    """x = m - y :  d_n x = Lam x'' - 2 Lam' x' - 2 Lam'   (pointwise, 3-point formulas)"""
    n = y.size
    lo = np.zeros(n); di = np.zeros(n); up = np.zeros(n); rhs = np.empty(n)
    c0 = (1.0 if first else 1.5) / dn
    for i in range(n):
        ip = i + 1 if i < n - 1 else 0
        im = i - 1 if i > 0 else n - 1
        hp = y[ip] - y[i] + (1.0 if i == n - 1 else 0.0)
        hm = y[i] - y[im] + (1.0 if i == 0 else 0.0)
        d1 = (hm * (L[ip] - L[i]) / hp + hp * (L[i] - L[im]) / hm) / (hp + hm)
        w1p = hm / (hp + hm) / hp; w1m = -hp / (hp + hm) / hm
        w2p = 2 / (hp + hm) / hp; w2m = 2 / (hp + hm) / hm
        up[i] = -(L[i] * w2p - 2 * d1 * w1p)
        lo[i] = -(L[i] * w2m - 2 * d1 * w1m)
        di[i] = c0 - up[i] - lo[i]
        rhs[i] = ((xo[i] / dn) if first else (4 * xo[i] - xoo[i]) / (2 * dn)) - 2 * d1
    return tri_periodic(lo, di, up, rhs)

def make_case(tt_target, seed=7):
    rng = np.random.default_rng(seed)
    for tt in range(tt_target + 1):
        m = rng.integers(2, 25)
        cs = [0.0]
        for q in range(m - 1):
            base = cs[rng.integers(len(cs))]
            cs.append(base + rng.choice([-1, 1]) * 10 ** rng.uniform(-9, -0.6))
        cs = ((np.array(cs) + 0.5) % 1.0) - 0.5
        cs = np.unique(np.round(cs, 14))
        b = 10 ** rng.uniform(-11, -9.5)
        cs2 = [cs[0]]
        for x in cs[1:]:
            if x - cs2[-1] > 60 * b: cs2.append(x)
        cs = np.array(cs2)
        M = 10 ** rng.uniform(-6, 0, cs.size)
        bg = 10 ** rng.uniform(-14, -4)
    return cs, b, M, bg

def run_case(cs, b, M, bg, eps, dn, nmin=-76, ceps=2.4):
    W = np.full(cs.size, b)
    y = make_grid(cs, W, eps)
    lam0 = density(y, cs, W, M, bg)
    R = Run(y, lam0, nmin, 4, dn, ceps * eps)
    # x evolution on the stored grids
    maxz = 0; ming = 9; wg = None; wz = None
    x = np.zeros(R.idx[0].size); xo = x
    for j in range(1, len(R.n)):
        if R.idx[j].size != x.size:
            pos = np.searchsorted(R.idx[j - 1], R.idx[j]); x = x[pos]; xo = xo[pos]
        yy = R.y0[R.idx[j]]
        xn = step_x(yy, R.Lam[j], x, xo, dn, j == 1)
        xo, x = x, xn
        z = np.abs(x) / np.sqrt(R.Lam[j])
        if z.max() > maxz: maxz = z.max(); wz = (R.n[j], yy[z.argmax()])
        if j > 1:
            _, l, a, k, e, p = R.geom(j)
            g = e - p / 2
            if g.min() < ming:
                ming = g.min(); i = g.argmin(); wg = (R.n[j], yy[i], e[i], p[i], l[i])
    return maxz, wz, ming, wg, y.size

if __name__ == '__main__':
    # locate the bad case
    for tt in range(10, 20):
        cs, b, M, bg = make_case(tt)
        r = run_case(cs, b, M, bg, 0.05, 0.02)
        print(tt, 'npts', r[4], 'max|z| %.4f at n=%.2f y=%.3e' % (r[0], *r[1]), ' min gamma %.3e at n=%.2f y=%.5e e=%.4f p=%.4f l=%.2e' % (r[2], *r[3]))
        sys.stdout.flush()
