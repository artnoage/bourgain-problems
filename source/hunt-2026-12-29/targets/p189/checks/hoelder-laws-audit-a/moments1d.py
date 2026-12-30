"""D=1, eps=1: uniformity in the energy of
  (2.4)  E ||A_[1,n](e)||^{-1}                (transfer matrices),
  Lemma 2: E |G_[1,n](1,n;e)|^s and E|G_[1,n](x,y;e)|^s, s=alpha/2,
for |e| from 0 to 10^4.  Everything is computed with normalised products (no overflow).
Numerical evidence only."""
import sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from laws import CANTOR3, GAUSS, CAUCHY, SQUARE, CANTOR8

LAWS = {"cantor": (CANTOR3, 3.0), "cantor8": (CANTOR8, 3.0), "gauss": (GAUSS, 1.0), "cauchy": (CAUCHY, 1.0), "square": (SQUARE, 3.0)}
NS = (1, 2, 4, 8, 16, 32, 64)


def run(args):
    name, e, seed = args
    law, scale = LAWS[name]
    rng = np.random.default_rng(seed)
    M = 40000
    s = law.alpha / 2
    n = max(NS)
    V = scale * law.sample(rng, (M, n))
    # A_[1,k] = T(v_k)...T(v_1), T(v)=[[e-v,-1],[1,0]]
    a = np.ones(M); b = np.zeros(M); c = np.zeros(M); d = np.ones(M)
    lg = np.zeros(M)
    out = {}
    for k in range(1, n + 1):
        t = e - V[:, k - 1]
        a, b, c, d = t * a - c, t * b - d, a, b
        nrm = np.sqrt(a * a + b * b + c * c + d * d)
        a /= nrm; b /= nrm; c /= nrm; d /= nrm
        lg += np.log(nrm)
        if k in NS:
            # operator norm of the normalised 2x2 matrix: singular values from HS norm 1 and det
            det = np.abs(a * d - b * c)
            op = np.sqrt((1 + np.sqrt(np.maximum(0, 1 - 4 * det * det))) / 2)
            inv = np.exp(-(lg)) / op
            # |G_[1,k](1,k;e)| = 1/|y_k|, y_k = (1,1) entry of A_[1,k]
            with np.errstate(divide="ignore"):
                g = np.exp(-lg * s) / np.abs(a) ** s
            out[k] = (inv.mean(), g.mean())
    return name, e, out


def main():
    grid = [0, 0.3, 0.5, 1, 1.5, 1.8, 2, 2.2, 2.5, 3, 4, 5, 7, 10, 30, 100, 1000, 10000]
    grid = sorted(set([-x for x in grid] + grid))
    jobs = [(nm, e, 1000 * i + int(j)) for i, nm in enumerate(LAWS) for j, e in enumerate(grid)]
    res = {}
    with ProcessPoolExecutor(8) as ex:
        for nm, e, out in ex.map(run, jobs):
            res[(nm, e)] = out
    for nm in LAWS:
        law, scale = LAWS[nm]
        C1 = max(law.S(r / scale) / r ** law.alpha for r in np.logspace(-8, 2, 4000))
        a = law.alpha
        K = 2 * (2 ** a * C1) ** 0.5
        print(f"\n{law.name}, scale {scale}: alpha={a:.4f}, C_1={C1:.4f}, s=alpha/2, K(s) <= {K:.3f}")
        print("  n | sup_e E||A_n(e)||^-1 (at e) | sup_e E|G(1,n;e)|^s (at e) | the same at |e|=10^4")
        for k in NS:
            i1 = max(grid, key=lambda e: res[(nm, e)][k][0])
            i2 = max(grid, key=lambda e: res[(nm, e)][k][1])
            print(f"  {k:3d} | {res[(nm, i1)][k][0]:.3e} ({i1}) | {res[(nm, i2)][k][1]:.3e} ({i2}) | {res[(nm, 10000)][k][0]:.1e}, {res[(nm, 10000)][k][1]:.1e}")


if __name__ == "__main__":
    main()
