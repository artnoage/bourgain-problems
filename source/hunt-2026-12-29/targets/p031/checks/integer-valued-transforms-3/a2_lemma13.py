"""Lemma 13 and Step 1 of Lemma 14: explicit maps V, V', estimate (10.4), and V'P_{[N)\\A}V."""
import numpy as np

rng = np.random.default_rng(2)


def bump(x):
    x = np.asarray(x, float)
    out = np.zeros_like(x)
    p = x > 0
    out[p] = np.exp(-1.0 / x[p])
    return out


def step(x):
    """0 for x<=0, 1 for x>=1"""
    a = bump(x)
    b = bump(1 - np.asarray(x, float))
    return a / (a + b)


def b0(x):
    x = np.asarray(x, float)
    return step(2 * x) * (1 - step(2 * (x - 1)))   # 0 outside (0,3/2), 1 on [1/2,1]


def b1(x):
    x = np.asarray(x, float)
    return bump(4 * (x - 0.5)) * bump(4 * (1 - x)) * np.exp(2)  # support (1/2,1)


def build(L, N):
    Np = int(np.floor(N / L - 0.5))
    ks = np.arange(1, 2 * L)
    p = b0(ks / L) / L
    g = L / b1(ks / L).sum()
    ps = g * b1(ks / L)
    return Np, ks, p, ps


def V(gc, L, N, ks, p):
    f = np.zeros(N, complex)
    for j, c in enumerate(gc):
        idx = j * L + ks
        ok = p != 0
        assert idx[ok].max() < N and idx[ok].min() >= 1
        f[idx[ok]] += c * p[ok]
    return f


def Vp(f, L, N, Np, ks, ps):
    w = np.zeros(Np + 1, complex)
    for j in range(Np + 1):
        idx = j * L + ks
        ok = (ps != 0) & (idx < N)
        w[j] = np.sum(ps[ok] * f[idx[ok]])
    return w


def absvals(coef, ks, G):
    a = np.zeros(G, complex)
    np.add.at(a, ks % G, coef)
    return np.abs(np.fft.ifft(a) * G)


print("%5s %6s %5s | %9s | %7s %7s | %s" % ("L", "N", "N'", "V'V-1", "|V|<=", "|W|<=", "max over q of |P_D V| bound/(1/q+1/L), one point: L*|psi|_1"))
for L, N in [(4, 12), (5, 40), (8, 24), (16, 100), (32, 1000), (64, 5000), (128, 4000), (101, 9999)]:
    Np, ks, p, ps = build(L, N)
    assert Np >= N / (2 * L)
    g = rng.normal(size=Np) + 1j * rng.normal(size=Np)
    w = Vp(V(g, L, N, ks, p), L, N, Np, ks, ps)
    err = max(np.abs(w[:Np] - g).max(), abs(w[Np]))
    G = 64 * L
    psi = absvals(p, ks, G)
    psis = absvals(ps, ks, G)
    nV = psi.max()
    nW = psis.reshape(L, G // L).sum(axis=0).max() / L
    ratios = []
    for q in [1, 2, 3, 5, 7, 8, 16, 31, 64, 100, 128, 257, 1000]:
        # grid divisible by q
        GG = q * int(np.ceil(64 * L / q))
        ph = absvals(p, ks, GG).reshape(q, GG // q).sum(axis=0).max() / q
        ratios.append(ph / (1 / q + 1 / L))
    print("%5d %6d %5d | %9.1e | %7.3f %7.3f | %.3f   %.3f" % (L, N, Np, err, nV, nW, max(ratios), L * psi.mean()))

print()
print("Step 1 of Lemma 14: V' P_{[N)\\A} V is a diagonal multiplier; estimated norm (max over random polynomials) and largest entry")
for L, q, l in [(32, 101, 1), (32, 101, 3), (64, 1009, 3), (64, 64, 2), (64, 128, 4), (16, 7, 1)]:
    N = 60 * L
    Np, ks, p, ps = build(L, N)
    A = np.ones(N, bool)
    for i in range(l):
        qq = q + rng.integers(0, 3)
        A[np.arange(N) % qq == rng.integers(0, qq)] = False
    # matrix of V' P_{complement} V
    M = np.zeros((Np, Np), complex)
    for j0 in range(Np):
        e = np.zeros(Np)
        e[j0] = 1
        f = V(e, L, N, ks, p)
        f[A] = 0
        M[:, j0] = Vp(f, L, N, Np, ks, ps)[:Np]
    off = np.abs(M - np.diag(np.diag(M))).max()
    d = np.diag(M)
    best = 0
    G = 32 * Np
    for _ in range(300):
        c = rng.normal(size=Np) + 1j * rng.normal(size=Np)
        den = np.abs(np.fft.ifft(c, G)).max()
        best = max(best, np.abs(np.fft.ifft(c * d, G)).max() / den)
    print("L=%d moduli about %d, l=%d: off-diagonal %.1e, largest entry %.3f, sampled norm %.3f, (number of terms)*(1/q+1/L) = %.3f" % (
        L, q, l, off, np.abs(d).max(), best, (2 ** l - 1) * (1 / q + 1 / L)))
