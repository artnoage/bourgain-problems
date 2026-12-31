"""Monte Carlo for Section 3.2 - 3.5: u, eta, (3.6), (3.10), (3.12) and the differential inequality
eta' <= (kappa^2/2) E omega (integrated over [0,t]).  kappa may be larger than 1 here: the proof does not use kappa <= 1."""
import sys
import numpy as np
from lib3 import *

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 3)
S = int(sys.argv[2]) if len(sys.argv) > 2 else 300
cases = [((2, 2, 2), .3, 1., None), ((2, 2, 2), .15, 1., None), ((2, 2, 2, 2), .2, 1., None), ((3, 3), .2, 1., None),
         ((5,), .25, 1.2, None), ((6,), .25, 1., 3), ((4, 2), .2, 1., 4), ((2, 2, 2, 2), .2, 1., 6), ((2,) * 5, .2, 1., None),
         ((3, 3), .2, 2., 4)]
ts = np.linspace(0, 1, 9)
print('columns: t, eta, (kappa^2/2) int_0^t E omega, E Delta/ell, last/ell and its bound, fourth/ell and its bound')
for mods, delta, kappa, size in cases:
    G = Grp(mods)
    nz = [k for k in range(G.n) if k != G.zero]
    A = nz
    if size:
        while True:
            A = sorted(rng.choice(nz, size=size, replace=False))
            if len(G.gen(A)) == G.n:
                break
    ell = G.ell
    K = len(A) / ell
    TA = G.T[A]
    phi = TA.real.sum(0) / K
    cF = lambda s: np.log(np.exp(s * phi).mean())
    k2 = kappa ** 2
    rec = np.zeros((len(ts), S, 6))
    E2 = np.exp(2 * k2 * phi[G.sub])
    for r in range(S):
        M1 = kappa / np.sqrt(K) * (rng.normal(size=len(A)) + 1j * rng.normal(size=len(A)))
        h1 = (M1 @ TA).real
        for i, t in enumerate(ts):
            h = np.sqrt(t) * h1
            nu, lo, up, lam = V(G, h, delta)
            w = np.exp(h - h.max())
            lz = h.max() + np.log(w.mean())
            mu = w / w.sum()
            c = np.abs(G.hat(nu))
            act = [k for k in nz if c[k] >= delta - 1e-8]
            EA, _ = cond_exp(G, nu, G.gen(act), TA)
            om = (nu * np.abs(EA) ** 2).sum() / len(A)
            rec[i, r] = lo, lz - lo, om, np.log(mu @ E2 @ mu), np.log((np.abs(G.hat(mu)) ** 4).sum()), lz
    m = rec.mean(1)
    sd = rec.std(1) / np.sqrt(S)
    eta = k2 * ts / 2 - m[:, 0] / ell
    I = np.concatenate([[0], np.cumsum((m[1:, 2] + m[:-1, 2]) / 2 * np.diff(ts))]) * k2 / 2
    print(f'--- {mods} delta={delta} kappa={kappa} |A|={len(A)} K={K:.2f} samples={S} (stat. error of eta(1): {sd[-1, 0] / ell:.4f})')
    for i in (1, 2, 4, 6, 8):
        t = ts[i]
        print(f'{t:.3f}  {eta[i]:.4f} {I[i]:.4f}  {m[i, 1] / ell:.4f}   {m[i, 3] / ell:.4f} {cF(2 * k2 + k2 * t) / ell + 2 * eta[i]:.4f}'
              f'   {m[i, 4] / ell:.4f} {2 * cF(3 * k2 * t) / ell + 4 * eta[i]:.4f}')
