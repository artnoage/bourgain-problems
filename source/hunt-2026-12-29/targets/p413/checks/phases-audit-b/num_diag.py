"""E near f(0), phi = 1/2: decay of the box Green's function from a diagonal site along the diagonal, as a function of (E-f_0)*lam^2.
Box |n_i| <= N.  rate = -log( max_{|y|=N} |G(0,y)| / |G(0,0)|-free normalization ) / N, i.e. -log(max_{|y|=N}|G(0,y)|)/N; median and 10%-quantile
over random theta_1.  Text: outside the window |E-f_0| >= lam^{-2+alpha} strip sites are M-good for most phases (rate >= 1/40)."""
import os
os.environ["OMP_NUM_THREADS"] = "1"; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as sla
from multiprocessing import Pool

OM = (np.sqrt(5) - 1) / 2


def rate(a):
    lam, eta, f0, x, N, th = a
    n = np.arange(-N, N + 1); m = len(n)
    A = sp.diags([1 / lam, 1 / lam], [1, -1], shape=(m, m))
    h1 = A + sp.diags(np.cos(2 * np.pi * (th + n * OM)))
    h2 = A + sp.diags(np.cos(2 * np.pi * (th + 0.5 + eta + n * OM)))
    I = sp.identity(m)
    d = (n[:, None] == n[None, :]).astype(float).ravel() * f0
    H = sp.kron(h1, I) + sp.kron(I, h2) + sp.diags(d)
    E = f0 + x / lam ** 2
    b = np.zeros(m * m); b[N * m + N] = 1
    g = sla.spsolve((H - E * sp.identity(m * m)).tocsc(), b).reshape(m, m)
    bd = max(np.abs(g[0]).max(), np.abs(g[-1]).max(), np.abs(g[:, 0]).max(), np.abs(g[:, -1]).max())
    return -np.log(bd) / N


if __name__ == "__main__":
    rng = np.random.default_rng(5)
    th = rng.uniform(0, 1, 64)
    with Pool(8) as pool:
        for lam, f0, eta in ((20.0, 0.7, 0.0), (20.0, 0.15, 0.0), (20.0, 0.7, 1e-3), (20.0, 3.2, 0.0)):
            print(f"lam={lam:g} f0={f0} eta={eta:g}: (E-f0)*lam^2 : rate median [10%-quantile] for N=10, 20, 30")
            for x in (-200, -60, -20, -6, -2, -0.6, 0.6, 2, 6, 20, 60, 200):
                row = []
                for N in (10, 20, 30):
                    r = np.array(pool.map(rate, [(lam, eta, f0, x, N, t) for t in th]))
                    row.append(f"{np.median(r):6.3f} [{np.quantile(r, .1):6.3f}]")
                print(f"   {x:7.1f} : " + "  ".join(row))
