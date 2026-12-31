"""Consistency tests for Lemma 14, Corollary D(b), 12.1 and 12.6.
(i) The relative projection constant of X_A in C(T) is ||sum_{j in A} e^{ijt}||_{L1}. If X_A is lambda-isomorphic to t_n, the
    quotient of the two projection constants is between 1/lambda and lambda. (C(K)-spaces: relative = absolute constant.)
(ii) L1 norm of the triangle kernel of 12.1 divided by (log N)^2.
(iii) sup_z int |kappa(<z,w>)| dsigma(w) of 12.6."""
import numpy as np
from math import comb, pi, log

rng = np.random.default_rng(3)


def L1set(ind):
    N = len(ind)
    G = 16 * N
    return np.abs(np.fft.fft(ind.astype(float), G)).mean()


def tn(n):
    return L1set(np.ones(n))


print("(i) quotient of projection constants of X_A and t_n")
for l in [1, 2, 3, 4]:
    lo, hi = 9e9, 0
    for trial in range(400):
        N = int(rng.integers(2, 6000))
        A = np.ones(N, bool)
        for i in range(l):
            kind = rng.integers(0, 4)
            if kind == 0:
                A[rng.integers(0, N)] = False
            else:
                q = int(rng.integers(2, 12)) if kind == 1 else int(rng.integers(2, max(3, int(N ** 0.5) + 2))) if kind == 2 else int(rng.integers(2, N + 1))
                A[np.arange(N) % q == rng.integers(0, q)] = False
        n = A.sum()
        if n == 0:
            continue
        x = L1set(A) / tn(n)
        lo, hi = min(lo, x), max(hi, x)
    print("  l=%d: between %.3f and %.3f" % (l, lo, hi))

print("(i') Corollary D(b): ||D_n||_1/log(n+1) and interpolation norm/log(n+1)")
for n in [1, 2, 3, 10, 100, 1000, 10000]:
    a = tn(n)
    G = 64
    # sup_t (1/n) sum_j |D_n(t-2 pi j/n)|
    t = (np.arange(G) + 0.5) / G * 2 * pi / n
    s = np.zeros(G)
    for j in range(n):
        x = t - 2 * pi * j / n
        s += np.abs(np.sin(n * x / 2) / np.sin(x / 2)) / n
    print("  n=%6d: %.3f %.3f" % (n, a / log(n + 1), s.max() / log(n + 1)))

print("(ii) triangle kernel")
for N in [16, 64, 256, 1024, 2000]:
    M = 4 * (N + 1)
    # sum over s, exact summation in t by FFT for blocks of s
    tot = 0.0
    ks = np.arange(N + 1)
    S = 2 * pi * (np.arange(M) + 0.5) / M
    for s in S:
        # c_k = sum_{j<=N-k} e^{ijs}
        c = (np.exp(1j * (N + 1 - ks) * s) - 1) / (np.exp(1j * s) - 1)
        tot += np.abs(np.fft.fft(c, M)).mean()
    v = tot / M
    print("  N=%5d: ||D||_1 = %7.3f, /(log N)^2 = %.3f, t_n-value for the same dimension %.3f" % (N, v, v / log(N) ** 2, tn((N + 1) * (N + 2) // 2) if N <= 256 else float('nan')))


def bump(x):
    x = np.asarray(x, float)
    out = np.zeros_like(x)
    p = x > 0
    out[p] = np.exp(-1.0 / x[p])
    return out


def step(x):
    a = bump(x)
    b = bump(1 - np.asarray(x, float))
    return a / (a + b)


print("(iii) 12.6: int |kappa| dsigma, K = 2, theta = 1 on [1/2,2], 0 outside [1/4,4]")
K = 2
for m in [1, 2, 3, 4]:
    out = []
    for n in [2, 5, 20, 80, 200]:
        k = np.arange(0, 2 * K * n + 1)
        th = step((k / n - 0.25) * 4) * (1 - step((k / n - K) / K))
        c = np.array([comb(int(x) + m - 1, m - 1) for x in k], float)
        G = 8 * len(k)
        if m == 1:
            out.append(np.abs(np.fft.fft(th * c, G)).mean())
        else:
            # radial integral in tau, r = e^{-tau/n}
            taus = np.linspace(0, 60, 1500)
            w = np.zeros(len(taus))
            for i, tau in enumerate(taus):
                rr = np.exp(-tau / n)
                w[i] = np.abs(np.fft.fft(th * c * rr ** k, G)).mean() * 2 * (m - 1) * (1 - rr ** 2) ** (m - 2) * rr * rr / n
            out.append(np.sum((w[1:] + w[:-1]) / 2 * np.diff(taus)))
    print("  m=%d, n=2,5,20,80,200:" % m, " ".join("%.3f" % x for x in out))
