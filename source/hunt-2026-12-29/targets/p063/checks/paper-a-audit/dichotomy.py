"""Floating point illustration of Theorem 1: lower bounds for sigma_w(lambda) by alternating maximization.

Lambda = P^{-1/2} sum a_{n1} b_{n2} c_{-n1-n2} B(n1/P, n2/P) on a torus of length P (the numbers are lower bounds for the
periodic form with period P = 2, which behaves like the form on R).
Frequencies |xi| <= lambda, and |xi| >= lambda/2 for one chosen function.  Not a proof.
"""
import sys
import numpy as np

P = 2
rng = np.random.default_rng(0)


def bump(s):
    o = np.zeros_like(s)
    m = np.abs(s) < 1
    o[m] = np.exp(1 - 1 / (1 - s[m]**2))
    return o


def cantor_gaps(K, l0, l1, frac=0.5):
    """fat Cantor set in [l0,l1]; step k removes 2^(k-1) middle gaps of length frac*(l1-l0)*4^-k; total = frac*(l1-l0)/2"""
    comps = [(l0, l1)]; g = []
    for k in range(1, K + 1):
        l = frac * (l1 - l0) * 4.0**(-k)
        new = []
        for u, v in comps:
            c = (u + v) / 2
            g.append((c - l / 2, c + l / 2)); new += [(u, c - l / 2), (c + l / 2, v)]
        comps = new
    return g


gl = cantor_gaps(10, 0.0, 1.0, 1.0)


def alpha_cantor(y):
    """log(1+e^y) plus a C^1 perturbation that is positive exactly on the gaps (up to step 10) and vanishes on the set."""
    a = np.log1p(np.exp(y))
    for u, v in gl:
        m = (y > u) & (y < v)
        L = v - u
        # bump of size comparable to L^{1.2}: derivative ~ L^{0.2} -> 0, so the sum is C^1 (not C^2)
        a[m] += 0.5 * L**1.2 * bump((y[m] - (u + v) / 2) / (L / 2))
    return a


def run(name, alpha, lam, which, starts=2, iters=80):
    n = int(lam * P)
    N = np.arange(-n, n + 1)
    ny = max(6000, int(20 * lam))
    y = np.linspace(0, 1, ny + 1)[1:-1]; dy = 1 / ny
    w = bump((y - 0.5) / 0.5)
    al = alpha(y)
    E1 = np.exp(2j * np.pi * np.outer(N / P, al)); E2 = np.exp(2j * np.pi * np.outer(y, N / P))
    B = (E1 * (w * dy)) @ E2
    idx = -(N[:, None] + N[None, :]) + n            # index of n3 = -n1-n2
    ok = (idx >= 0) & (idx <= 2 * n)
    idc = np.where(ok, idx, 0)
    B = np.where(ok, B, 0)
    hi = np.abs(N) >= n / 2
    mask = [np.ones_like(hi, bool) for _ in range(3)]
    mask[which] = hi
    best = 0
    # start number 0: the resonant test functions (3.1) with c = A = B = 1, frequencies up to lambda
    ng = 16 * n; u = np.arange(ng) * P / ng; tt = lam / np.exp(2.0)
    win = lambda x, a, b: bump((x - (a + b) / 2) / ((b - a) / 2))
    res = [win(u, 0.5, 2.0) * np.exp(2j * np.pi * tt * np.exp(u)), win(u, 0.0, 1.7) * np.exp(-2j * np.pi * tt * np.exp(u)),
           win(u, 0.0, 0.8) * np.exp(-2j * np.pi * tt * np.exp(u))]
    res = [np.fft.fft(z)[N] * mask[i] for i, z in enumerate(res)]
    for st in range(starts + 1):
        v = [(rng.normal(size=2 * n + 1) + 1j * rng.normal(size=2 * n + 1)) * mask[i] for i in range(3)]
        if st == 0:
            v = [z.copy() for z in res]
        v = [u / np.linalg.norm(u) for u in v]
        val = 0
        for it in range(iters):
            C = v[2][idc]
            M = B * C
            u = np.conj(M @ v[1]) * mask[0]; v[0] = u / np.linalg.norm(u)
            u = np.conj(v[0] @ M) * mask[1]; v[1] = u / np.linalg.norm(u)
            T = B * v[0][:, None] * v[1][None, :]
            u = np.bincount(idc[ok], weights=T[ok].real, minlength=2 * n + 1) + 1j * np.bincount(
                idc[ok], weights=T[ok].imag, minlength=2 * n + 1)
            u = np.conj(u) * mask[2]
            nv = np.linalg.norm(u) / np.sqrt(P)
            v[2] = u / np.linalg.norm(u)
            if abs(nv - val) < 1e-5 * nv:
                val = nv
                break
            val = nv
        best = max(best, val)
    return best


lams = [16, 32, 64, 128, 256, 512]
maps = {
    "y^2 + y/4 (kappa' != 0)": lambda y: y**2 + y / 4,
    "log(1+e^y) (relation (iii) on R)": lambda y: np.log1p(np.exp(y)),
    "log(1+e^y) on a fat Cantor set only, C^1": alpha_cantor,
}
print("lower bounds for sigma_w(lambda), high frequencies in f / g; w = bump on (0,1), |w|_2 = %.3f"
      % np.sqrt(np.mean(bump(np.linspace(-1, 1, 10001))**2)))
for nm, al in maps.items():
    print(nm)
    for lam in lams:
        print("   lambda %4d :  " % lam + "   ".join("%.4f" % run(nm, al, lam, i) for i in range(2)), flush=True)
