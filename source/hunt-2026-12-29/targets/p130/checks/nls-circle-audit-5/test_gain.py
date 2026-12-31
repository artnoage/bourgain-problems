#!/usr/bin/env python3
"""First order (generating function F_(1), all phases replaced by absolute values = worst case):
   W_n = sum over |lambda|=4, k!=0, n in lambda of (1/|D|) prod_{other letters} |X| / a_n^{1/2}.
 (i)  a_j = A<j>^{-M}:   <n> W_n / A should be bounded in n and N   (gain 1/<n> in Lemma 3.6, needed for (10.1))
 (ii) a_j = s_j A<j>^{-M}, s Gaussian mixture law: W_n / (A^{1/2} tau_n) should be bounded (Lemma 13.2)."""
import numpy as np
rng = np.random.default_rng(3)


def W(N, M, s):
    m = np.arange(-N, N + 1)
    br = np.maximum(1, abs(m)).astype(float)
    x = np.sqrt(s) * br ** (-M / 2)          # |X_j| / A^{1/2}
    out = np.zeros(2 * N + 1)
    c = m[:, None]; d = m[None, :]
    for i, n in enumerate(m):
        a = c + d - n
        ok = (abs(a) <= N) & (c != n) & (d != n)
        aa = np.where(ok, a, 0)
        D = 2 * np.abs((n - c) * (n - d))
        t = np.where(ok, x[aa + N] * x[:, None] * x[None, :] / np.maximum(D, 1), 0)
        out[i] = t.sum() / x[i]
    return m, br, out


def draw(size):
    S = rng.gamma(2.0, 1.0, size); U = 1 - rng.random(size)
    return 2.0 ** (-np.floor(-np.log2(U))) * S


for M in (6, 8, 12):
    for N in (25, 50, 100, 200):
        m, br, w = W(N, M, np.ones(2 * N + 1))
        r = br * w
        print(f"M={M} N={N}: max <n>W_n = {r.max():.3f} at n={m[r.argmax()]}, value at n=N: {r[-1]:.3f}, at n=N/2: {r[N + N // 2]:.3f}")
print("Gaussian s")
for M in (6, 8, 12):
    for N in (25, 100, 200):
        worst = []
        for rep in range(20):
            ext = draw(8 * N + 1)
            s = ext[3 * N:5 * N + 1]
            m, br, w = W(N, M, s)
            tau = np.zeros(2 * N + 1)
            for i, n in enumerate(m):
                dd = np.arange(-2 * N, 2 * N + 1)
                wt = np.maximum(1, abs(dd)) ** -10.0
                tau[i] = (wt * (1 + np.sqrt(ext[n + dd + 4 * N] / s[i]) + np.sqrt(ext[-n + dd + 4 * N] / s[i]))).sum() / br[i]
            worst.append(((w / tau).max(), (br * w).max()))
        worst = np.array(worst)
        print(f"M={M} N={N}: max over 20 draws of max_n W_n/(tau_n/A^(1/2)) = {worst[:,0].max():.3f}; without the refinement max <n>W_n = {worst[:,1].max():.1f}")
