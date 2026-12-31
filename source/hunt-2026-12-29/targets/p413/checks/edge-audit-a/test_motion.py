"""(28.16), (28.15) and the numerical test in 28.11, item 8 (own code, double precision; an illustration, not a proof)."""
import numpy as np
from math import pi, sqrt, sin
import scipy.linalg as sl

def strip(v, F, om, th1, lam, eta, N, W, k=0):
    """H' of (27.24) on 0<=n<N, |n-m|<=W, real symmetric, index (n,d), d=n-m"""
    D = 2 * W + 1
    idx = lambda n, d: n * D + d + W
    H = np.zeros((N * D, N * D))
    for n in range(N):
        for d in range(-W, W + 1):
            m = n - d
            i = idx(n, d)
            xn, xm = th1 + n * om, th1 + m * om
            H[i, i] = lam * (v(xn) - v(xm + eta) + F(k + d))
            if n + 1 < N and d + 1 <= W:      # (n+1,m)
                j = idx(n + 1, d + 1); H[i, j] += 1; H[j, i] += 1
            if d - 1 >= -W:                   # (n,m+1), coefficient -1
                j = idx(n, d - 1); H[i, j] -= 1; H[j, i] -= 1
    return H, idx

cosv = lambda x: np.cos(2 * pi * x)

print("--- 28.11 item 8")
om, th1, lam = 0.47421, 0.1234, 1000.
# kappa_c: norm of the critical AMO with frequency 2 om
N0 = 4000
best = -9
for y in (0.0, 0.3, 0.71):
    d = 2 * np.cos(2 * pi * (y + 2 * np.arange(N0) * om)); e = np.ones(N0 - 1)
    best = max(best, sl.eigh_tridiagonal(d, e, select='i', select_range=(N0 - 1, N0 - 1))[0][0])
print("kappa_c =", 4 + best)
for ratio in (7.339, 8.039):
    u = sqrt(ratio) * abs(sin(pi * om))
    H, idx = strip(cosv, lambda j: u if j == 0 else 0.0, om, th1, lam, 0.0, 300, 2)
    # H acts with bandwidth <= 2W+2
    b = 6
    band = np.zeros((b + 1, H.shape[0]))
    for q in range(b + 1):
        band[q, :H.shape[0] - q] = np.diag(H, -q)
    ev = sl.eig_banded(band, lower=True, eigvals_only=True)
    sel = ev[np.abs(ev - u * lam) <= (u - 2) * lam / 2]
    r = 2 * u / (lam * sin(pi * om) ** 2)
    print("u^2/sin^2=%.3f u=%.5f: number %d, max|E-f(0)|/r_om = %.4f" % (ratio, u, len(sel), np.max(np.abs(sel - u * lam)) / r))

print("--- (28.16): lam^2 * sup_t (mass off the diagonal), start on the diagonal; and (28.15)")
gold = (sqrt(5) - 1) / 2
for name, v, F, u in (("cos,u=3", cosv, lambda j: 3.0 if j == 0 else 0.0, 3.0),
                      ("general v", lambda x: .6 * np.cos(2 * pi * x) + .2 * np.sin(6 * pi * x) + .1 * np.cos(10 * pi * x + 1), lambda j: 3.0 if j == 0 else (0.3 if j == 1 else 0.0), 3.0)):
    for lam in (15., 30., 60., 120.):
        N, W = 161, 3
        H, idx = strip(v, F, gold, 0.37, lam, 0.3 / lam ** 2, N, W)
        w, U = np.linalg.eigh(H)
        i0 = idx(N // 2, 0)
        off = np.ones(H.shape[0], bool)
        for n in range(N): off[idx(n, 0)] = False
        nn = np.repeat(np.arange(N), 2 * W + 1)
        mx = 0
        ts = np.concatenate([np.linspace(0, 3 / 1., 1500) / (lam / 10), np.random.default_rng(1).uniform(0, 20 * lam, 1500)])
        for t in ts:
            psi = U @ (np.exp(-1j * w * t) * U[i0])
            mx = max(mx, np.sum(np.abs(psi[off]) ** 2))
        # time average of the mass within |n-n0| < R*T, T=20*lam
        T = 25 * lam; acc = 0; tt = np.linspace(0, T, 400)
        inner = np.abs(nn - N // 2) < 0.02 * T / lam * 10 * 0.5
        for t in tt:
            psi = U @ (np.exp(-1j * w * t) * U[i0]); acc += np.sum(np.abs(psi[inner]) ** 2)
        print("%-10s lam=%5.0f  lam^2*sup off-diagonal mass = %.3f ; time average of mass in |n-n0|<%.1f, T=%d: %.3f" % (name, lam, lam ** 2 * mx, 0.02 * T / lam * 10 * 0.5, T, acc / len(tt)))
