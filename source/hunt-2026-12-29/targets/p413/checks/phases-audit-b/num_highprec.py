"""High precision (gmpy2, 220 bits) test of the crossing proposition in the regime lam^{-L} << |s| << 1, which double precision cannot reach.
sigma_min of (H_{t_*+s/2} - E) on functions supported in |n_i - p/2| <= L, operator normalized by lam, output layer kept (rectangular matrix A).
G = A^T A is banded in the lexicographic order; banded LDL^T, inverse iteration, Rayleigh quotient.
Printed: log10 sigma_min; and kappa = log(sigma_min)/log|s| (an upper bound for the power of |s| that is lost).
If the proposition is right, kappa must not grow proportionally to L."""
import sys
import numpy as np
import gmpy2
from gmpy2 import mpfr
from multiprocessing import Pool

gmpy2.get_context().precision = 220
PI2 = 2 * gmpy2.const_pi(220)
TOL = "1e-11"
OM = (gmpy2.sqrt(mpfr(5)) - 1) / 2
ZERO = mpfr(0)


def build_rows(L, p, lam, eta, f, E, s, tshift=0):
    """columns = sites of the box, given as sparse dicts row -> value"""
    lam = mpfr(lam); eta = mpfr(eta); E = mpfr(E); s = mpfr(s)
    lo = -((2 * L - p) // 2) if (2 * L - p) >= 0 else 0
    lo = int(np.ceil(p / 2 - L)); hi = int(np.floor(p / 2 + L))
    I = list(range(lo, hi + 1)); n = len(I)
    phi = mpfr(1) / 2 + eta
    ts = (mpfr(1) / 2 - phi - p * OM) / 2 + mpfr(tshift)
    t = ts + s / 2
    c1 = {a: gmpy2.cos(PI2 * (t + a * OM)) for a in I}
    c2 = {a: gmpy2.cos(PI2 * (phi + t + a * OM)) for a in I}
    h = 1 / lam
    cols = []
    for a in I:
        for c in I:
            d = {(a, c): c1[a] + c2[c] + mpfr(f.get(a - c, 0)) / lam - E}
            for da, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                d[(a + da, c + dc)] = h
            cols.append(d)
    return cols, n


def smin(args):
    gmpy2.get_context().precision = 220
    L, p, lam, eta, f, E, s, tshift = args
    cols, n = build_rows(L, p, lam, eta, f, E, s, tshift)
    N = n * n; bw = 2 * n
    # upper band storage: U[i][k] = G[i,i+k], k = 0..bw
    U = np.empty((N + bw, bw + 1), dtype=object); U[:] = ZERO
    offs = sorted({da * n + dc for da in range(-2, 3) for dc in range(-2, 3) if abs(da) + abs(dc) <= 2 and da * n + dc >= 0})
    for i in range(N):
        for k in offs:
            j = i + k
            if j < N:
                x = ZERO
                for r, v in cols[i].items():
                    w = cols[j].get(r)
                    if w is not None:
                        x += v * w
                U[i, k] = x
    # LDL^T: after step i row i of U holds D_i * L^T
    D = np.empty(N, dtype=object)
    for i in range(N):
        d = U[i, 0]; D[i] = d
        row = U[i, 1:].copy()
        l = row / d
        nz = [k for k in range(bw) if row[k] != 0 and i + 1 + k < N]
        for k in nz:
            U[i + 1 + k, 0:bw - k] -= l[k] * row[k:]
        U[i, 1:] = l
    rng = np.random.default_rng(0)
    x = np.array([mpfr(float(z)) for z in rng.normal(size=N)], dtype=object)
    lam_old = None
    for it in range(200):
        y = np.concatenate([x, np.array([ZERO] * bw, dtype=object)])
        for i in range(N):
            y[i + 1:i + 1 + bw] -= U[i, 1:] * y[i]
        z = y.copy(); z[:N] = z[:N] / D
        for i in range(N - 1, -1, -1):
            z[i] = z[i] - (U[i, 1:] * z[i + 1:i + 1 + bw]).sum()
        z = z[:N]
        q = (x * z).sum() / (x * x).sum()      # Rayleigh quotient of G^{-1}
        nr = gmpy2.sqrt((z * z).sum()); x = z / nr
        if lam_old is not None and abs(q - lam_old) < abs(q) * mpfr(TOL):
            break
        lam_old = q
    return float(gmpy2.log10(1 / gmpy2.sqrt(abs(q))))


if __name__ == "__main__":
    lam = 10
    cases = [("eta=0 f=3d0", 0, {0: 3}), ("eta=0 f=14,-2,5", 0, {0: 14, 1: -2, -1: 5}), ("eta=0 f=.5,.3,.3", 0, {0: "0.5", 1: "0.3", -1: "0.3"}),
             ("eta=1e-9 f=3d0", "1e-9", {0: 3})]
    S = [mpfr("0.7e-%d" % e) for e in (2, 4, 6, 8, 10)]
    Ls = [int(a) for a in sys.argv[1].split(",")] if len(sys.argv) > 1 else [8, 12, 16]
    with Pool(8) as pool:
        for name, eta, f in cases:
            for p in (0, 1):
                for Ename, Ef in (("0", lambda s: ZERO), ("0.3 s^2", lambda s: mpfr("0.3") * s * s)):
                    jobs = [(L, p, lam, eta, f, Ef(s), s, 0) for L in Ls for s in S]
                    r = np.array(pool.map(smin, jobs, chunksize=1)).reshape(len(Ls), len(S))
                    ls = np.array([float(gmpy2.log10(s)) for s in S])
                    for L, row in zip(Ls, r):
                        print(f"{name} p={p} E={Ename} L={L:2d}: log10 smin at s=.7e-2,-4,-6,-8,-10: " + " ".join(f"{x:7.2f}" for x in row) + "   kappa: " + " ".join(f"{x:5.2f}" for x in row / ls), flush=True)
