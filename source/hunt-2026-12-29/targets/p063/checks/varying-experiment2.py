"""Plausibility experiment (local maxima = lower bounds only, NOT a proof).

Torus R/L, L=2.  Lambda(a,b,c) = L^{-1/2} sum a_{k1} b_{k2} c_{k3} m(k1/L,k2/L), k1+k2+k3=0,
m(xi1,xi2) = int w(y) e(xi1 alpha(y)+xi2 y) dy, |k_i|/L <= lambda and |k_{i0}|/L >= lambda/2.
Trivial bound (0.1): |Lambda| <= ||w||_2 = 1 for w = 1_I, |I|=1.
usage: experiment2.py NAME i0 LAMS starts iters seed
"""
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from numpy.lib.stride_tricks import as_strided

L = 2.0


def weier(y):
    z = np.zeros_like(y)
    for j in range(0, 22):
        z += 2.0 ** (-0.5 * j) * np.cos(2 * np.pi * 2.0**j * y + j * j)
    return z


def coin(y, p0=0.7, depth=40):
    """distribution function of biased coin tossing: continuous, strictly increasing, derivative 0 a.e."""
    F, pr, t = np.zeros_like(y), np.ones_like(y), y.copy()
    for _ in range(depth):
        t = 2 * t
        b = t >= 1
        F += np.where(b, pr * p0, 0.0)
        pr *= np.where(b, 1 - p0, p0)
        t -= b
    return F


def setup(name, ny):
    lo, hi = (0.7, 1.7) if name == "y2" else (0.0, 1.0)
    y = lo + (np.arange(ny) + 0.5) * (hi - lo) / ny
    dy = (hi - lo) / ny
    u = y - lo
    if name == "affine":
        al = 0.6 * y
    elif name == "log1pe":
        al = np.log1p(np.exp(y))
    elif name == "y2":
        al = y**2
    elif name == "sin":  # alpha' = 0.55+0.35 cos(9y) in (0.2,0.9)
        al = 0.55 * y + 0.35 * np.sin(9 * y) / 9 + 0.5
    elif name == "rough":  # C^1, alpha' a Weierstrass function (nowhere differentiable), values in (0,1)
        ap = 0.55 + 0.09 * weier(y)
        assert ap.min() > 0.02 and ap.max() < 0.98, (ap.min(), ap.max())
        al = (np.cumsum(ap) - 0.5 * ap) * dy + 0.5
    elif name == "singular":  # C^1, alpha' strictly increasing with alpha''=0 a.e., values in (0.15,0.85)
        sub = 64
        yy = (np.arange(ny * sub) + 0.5) / (ny * sub)
        ap = 0.15 + 0.7 * coin(yy)
        al = (np.cumsum(ap) / (ny * sub))[sub // 2 - 1 :: sub] + 0.5
    elif name.startswith("pieces"):
        J = int(name[6:])
        al = np.log1p(np.exp(y)) + 0.35 * np.floor(u * J) / J
    elif name.startswith("affpieces"):
        J = int(name[9:])
        al = 0.6 * y + np.floor(u * J) / 8.0
    elif name.startswith("affgen"):  # affine pieces with generic (incommensurable) offsets
        J = int(name[6:])
        off = np.modf(np.sqrt(2.0) * np.arange(1, J + 1) ** 2)[0]
        al = 0.6 * y + 0.4 * off[np.minimum((u * J).astype(int), J - 1)]
    else:
        raise ValueError(name)
    return y, dy, al, np.ones_like(y)


def multiplier(al, w, y, dy, lam):
    K = int(L * lam)
    k = np.arange(-K, K + 1)
    s = np.arange(-2 * K, 2 * K + 1)
    # M1[k1,k2] = m(k1,k2); M3[k1,s] = m(k1, s-k1) restricted later
    E1 = np.exp(2j * np.pi * np.outer(k / L, al)).astype(np.complex64)
    E2 = np.exp(2j * np.pi * np.outer(k / L, y)).astype(np.complex64)
    M = (E1 * (w * dy).astype(np.complex64)) @ E2.T
    return k, M


def run(name, i0, lam, starts, iters, rng):
    ny = max(2048, 12 * lam)
    y, dy, al, w = setup(name, ny)
    k, M = multiplier(al, w, y, dy, lam)
    n = k.size
    K = (n - 1) // 2
    # sheared copy: N[k1,k3] = m(k1,-k1-k3), zero if |k1+k3|>K
    I, J3 = np.meshgrid(np.arange(-K, K + 1), np.arange(-K, K + 1), indexing="ij")
    k2 = -I - J3
    ok = np.abs(k2) <= K
    N = np.zeros_like(M)
    N[ok] = M[(I[ok] + K), (k2[ok] + K)]
    del I, J3, k2, ok
    hi = (np.abs(k) / L >= lam / 2).astype(np.float32)
    mask = [np.ones(n, np.float32)] * 3
    mask[i0 - 1] = hi
    st = 8

    def third(v):  # V[k1,k2] = v_{-k1-k2}
        big = np.zeros(4 * K + 1, np.complex64)
        big[K : 3 * K + 1] = v[::-1]
        return as_strided(big, shape=(n, n), strides=(st, st))

    x = np.arange(n) / n * L
    best, vals, arg = 0.0, [], None
    for s in range(starts):
        def rc():
            z = np.zeros(n, complex)
            for _ in range(rng.integers(1, 4)):
                x0, wd = rng.uniform(0, L), rng.uniform(0.1, 0.7)
                d = (x - x0 + L / 2) % L - L / 2
                z += np.exp(-((d / wd) ** 2)) * np.exp(
                    2j * np.pi * lam * (rng.uniform(-1, 1) * d + rng.uniform(-0.5, 0.5) * d**2))
            Z = np.fft.fftshift(np.fft.fft(z))
            return (Z / np.linalg.norm(Z)).astype(np.complex64)
        if s < 4 and (name.startswith("log") or name.startswith("pieces")):
            tt = (0.13, 0.2)[s // 2] * lam * (1 if s % 2 else -1)
            g = np.exp(-(((x - 0.8) / 0.5) ** 2)) * np.exp(-2j * np.pi * tt * np.exp(x))
            h = np.exp(-(((x - 0.3) / 0.3) ** 2)) * np.exp(-2j * np.pi * tt * np.exp(x))
            b = np.fft.fftshift(np.fft.fft(g)).astype(np.complex64)
            c = np.fft.fftshift(np.fft.fft(h)).astype(np.complex64)
        else:
            b, c = rc(), rc()
        b, c = b * mask[1], c * mask[2]
        b /= np.linalg.norm(b) + 1e-30
        c /= np.linalg.norm(c) + 1e-30
        old = 0.0
        for it in range(iters):
            T = M * third(c)
            a = np.conj(T @ b) * mask[0]
            a /= np.linalg.norm(a) + 1e-30
            b = np.conj(a @ T) * mask[1]
            b /= np.linalg.norm(b) + 1e-30
            c = np.conj(a @ (N * third(b))) * mask[2]
            v = float(np.linalg.norm(c))
            c /= v + 1e-30
            if it > 25 and abs(v - old) < 3e-5 * v:
                break
            old = v
        v /= np.sqrt(L)
        vals.append(v)
        if v > best:
            best, arg = v, (a, b, c)
    return best, sorted(vals, reverse=True), n


if __name__ == "__main__":
    name, i0 = sys.argv[1], int(sys.argv[2])
    lams = [int(s) for s in sys.argv[3].split(",")]
    starts, iters, seed = int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
    rng = np.random.default_rng(seed)
    row = []
    for lam in lams:
        t0 = time.time()
        best, vals, n = run(name, i0, lam, starts, iters, rng)
        row.append(best)
        print(f"{name:10s} i0={i0} lam={lam:4d} n={n:5d} best={best:.4f} top={[round(float(v),3) for v in vals[:4]]} {time.time()-t0:.0f}s", flush=True)
    if len(row) > 1:
        print(f"{name:10s} i0={i0} fitted exponent of the lower bound: {np.polyfit(np.log(lams), np.log(row), 1)[0]:.3f}", flush=True)
