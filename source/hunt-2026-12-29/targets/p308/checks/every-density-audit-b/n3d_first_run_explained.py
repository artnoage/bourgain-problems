"""Why did the first runs of n3 (n3_out_08.txt; unitary exterior, i.e. Theta real, and r != 0) give ratios near 1 ?
For real Theta the exact value of Im X is 0; the computed value is +-(round-off), and for Im X < 0 the function h is evaluated in the LOWER half plane.
We recompute the same samples with (a) the raw X, (b) Im X replaced by |Im X| + tiny (the boundary value from above, which is the limit of dissipative exteriors)."""
import os
os.environ['OPENBLAS_NUM_THREADS'] = '4'
import numpy as np, scipy.linalg as sla
import n3_cell_attack as n3
from cell import Cell
def run(L, nu, a, u, seed, eta, M=2000):
    rng = np.random.default_rng(seed + 1000 * L); c = Cell(L=L, k=3, nu=nu, a=a, u=u); slope = c.c0 - c.E; n = c.nz
    tr = n3.batch(c, rng, M); te = n3.batch(c, rng, M)
    Z0 = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)); U = np.linalg.qr(Z0)[0]; S = (U * np.sqrt(1 - eta)) @ U.T
    out = []
    for mode in ('raw', 'above'):
        res = []
        for H, be, x in (tr, te):
            tau, X = n3.tau_X(H, be, x, S)
            Xe = X if mode == 'raw' else X.real + 1j * (np.abs(X.imag) + 1e-13 * (1 + np.abs(X.real)))
            res.append((tau, X, n3.m_of_X(Xe, c.eps, slope, np.random.default_rng(0))))
        tau, X, m = res[0]; M0 = tau.conj().T @ tau; M1 = (tau.conj().T * m) @ tau
        lam, V = sla.eigh(M1, M0 + 1e-9 * np.trace(M0).real / n * np.eye(n))
        tau, X, m = res[1]; t2 = abs(tau @ V[:, -1]) ** 2
        neg = X.imag < 0
        out.append((np.sum(m * t2) / np.sum(t2), neg.mean(), np.median(np.abs(X.imag)), np.mean(m[neg]) if neg.any() else 0.0, np.mean(m[~neg]) if (~neg).any() else 0.0))
    return out
if __name__ == '__main__':
    for (nu, a, u) in ((0.8, 3.7, 0.2), (0.8, -0.2, -0.4)):
        for L in (8, 10, 12):
            for eta in (0.0, 1e-12, 1e-6):
                o = run(L, nu, a, u, 0, eta)
                print('nu=%.1f a=%.1f L=%2d eta=%.0e : raw ratio %.4f (share Im X<0: %.2f, median|Im X| %.1e, mean m on Im X<0: %.3f, on Im X>=0: %.3f)   boundary value from above: ratio %.4f'
                      % (nu, a, L, eta, *o[0], o[1][0]), flush=True)
