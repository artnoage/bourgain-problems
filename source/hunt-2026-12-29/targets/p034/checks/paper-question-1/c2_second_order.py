"""Lemma 3.1: V(M+xi) >= V(M) + int h_xi dnu_M + 1/2 ||h_xi - E_M h_xi||^2 - 8|xi|^3 for |xi|_1 <= r_M,
J(xi) = 0, and the second derivative of V against ||h_xi - E_M h_xi||^2 (finite differences)."""
import numpy as np
from lib3 import *

rng = np.random.default_rng(1)
cases = [((2, 2, 2), .3), ((2, 2, 2), .15), ((3, 3), .3), ((3, 3), .15), ((5,), .3), ((6,), .25), ((4, 2), .3),
         ((4, 2), .12), ((2, 2, 2, 2), .2), ((9,), .2), ((12,), .2), ((3, 3, 2), .15)]
print('group, delta: tests, max gap of V, min over tests of [V(M+xi)-V(M)-int h_xi - q/2]/|xi|^3 (must be >= -8),'
      ' min D2V/q, max |J|, mean number of active characters')
for mods, delta in cases:
    G = Grp(mods)
    nz = [k for k in range(G.n) if k != G.zero]
    worst, gapmax, ratio, Jmax, act, cnt = np.inf, 0, np.inf, 0, 0, 0
    for rep in range(12):
        A = sorted(rng.choice(nz, size=rng.integers(1, len(nz) + 1), replace=False))
        scale = rng.choice([.5, 1.5, 4.])
        M = scale * (rng.normal(size=len(A)) + 1j * rng.normal(size=len(A))) / np.sqrt(len(A))
        TA = G.T[A]
        h = (M @ TA).real
        nu, lo, up, lam = V(G, h, delta)
        gapmax = max(gapmax, up - lo)
        c = np.abs(G.hat(nu))
        active = [k for k in nz if c[k] >= delta - 1e-8]
        act += len(active)
        U = G.gen(active)
        rest = [delta - c[k] for k in nz if k not in active]
        r = min([.25] + [x / 2 for x in rest])
        g = nu * G.n
        for _ in range(6):
            xi = rng.normal(size=len(A)) + 1j * rng.normal(size=len(A))
            xi /= np.abs(xi).sum()
            hx = (xi @ TA).real
            Eh, mass = cond_exp(G, nu, U, hx[None, :].astype(complex))
            f = hx - Eh[0].real
            q = (nu * f * f).sum()
            Jmax = max(Jmax, abs((nu * f * (h - np.log(g))).sum()))
            for s in (r, r / 3):
                _, lo2, up2, _ = V(G, h + s * hx, delta)
                gapmax = max(gapmax, up2 - lo2)
                worst = min(worst, (up2 - lo - s * (nu * hx).sum() - s * s * q / 2) / s ** 3)
                cnt += 1
            s = 1e-3
            _, a, _, _ = V(G, h + s * hx, delta)
            _, b, _, _ = V(G, h - s * hx, delta)
            d2 = (a + b - 2 * lo) / s ** 2
            if q > 1e-3:
                ratio = min(ratio, d2 / q)
    print(mods, delta, cnt, f'{gapmax:.1e}  {worst:8.4f}  {ratio:7.4f}  {Jmax:.1e}  {act / 12:.1f}')
