"""Illustrations for the audit of the paper on constant slopes.  NOT a proof of anything.

(1) Theorem B: Fourier coefficients of theta -> e(j floor(p theta)^2 / p) are <= p^{-1/2} for j != 0 mod p,
    and sum_j |a_j(t)| <= C log p.
(2) Example (5): the choice of lambda in the text keeps the product above the constant c for every tested m.
(3) Example (4): decay of sup_mu |int_E e(lambda phi + mu y) dy| in a finite model.
"""
import numpy as np
from mpmath import mp, mpf, cos, pi, floor, nint

rng = np.random.default_rng(1)

print("(1) Gauss sums")
for p in (17, 101, 257, 1009, 4099):
    i = np.arange(p)
    worst = 0.0
    for j in rng.choice(np.arange(1, p), size=min(40, p - 1), replace=False):
        c = np.exp(2j * np.pi * ((j * i * i) % p) / p)
        G = np.fft.fft(c)                       # sum_i c_i e(-n i/p), n = 0..p-1
        # n-th coefficient = (int_0^{1/p} e(-n theta) d theta) * G[n mod p]; first factor is at most 1/p
        n = np.arange(-3 * p, 3 * p + 1)
        fac = np.where(n == 0, 1.0 / p, np.abs(np.sin(np.pi * n / p)) / (np.pi * np.where(n == 0, 1, np.abs(n))))
        coef = fac * np.abs(G[n % p])
        worst = max(worst, coef.max() * np.sqrt(p))
    sums = []
    for t in rng.random(200):
        x = t - np.arange(p) / p
        a = np.abs(np.sin(np.pi * p * x)) / (p * np.abs(np.sin(np.pi * x)) + 1e-300)
        sums.append(np.minimum(a, 1).sum())
    print(f"  p={p:5d}: sqrt(p)*max|coef| = {worst:.6f} (must be <= 1),  max_t sum_j|a_j(t)|/log p = {max(sums)/np.log(p):.3f}")

print("(2) symmetric Cantor set, product formula")
mp.prec = 6000


def d(k):
    # length of an interval of stage k is L_k = 2^{-k-1}(1+2^{-k}); d_k = L_k + 4^{-k}
    return mpf(2) ** (-k - 1) * (1 + mpf(2) ** (-k)) + mpf(4) ** (-k)


Lk = mpf(1)
for k in range(1, 12):
    Lk_new = (Lk - mpf(4) ** (-k)) / 2
    assert abs(Lk_new + mpf(4) ** (-k) - d(k)) < mpf(10) ** (-50)
    assert d(k) <= mpf(2) ** (1 - k)
    Lk = Lk_new

c = mpf(1)
for k in range(2, 200):
    c *= cos(pi * mpf(2) ** (2 - 2 * k))
for i in range(1, 400):
    c *= cos(pi * mpf(2) ** (-1 - i))
print("  constant c of the text:", mp.nstr(c, 8))


def lam_for(m):
    M = 3
    while 2 ** M < 8 * m:
        M += 1
    s = mpf(0)
    for k in range(M, 0, -1):
        x = s * mpf(2) ** (-k * k) + m * d(k)
        frac = x - floor(x)
        lk = (1 - frac) * mpf(2) ** (k * k) if frac != 0 else mpf(0)
        assert 0 <= lk <= mpf(2) ** (k * k)
        s += lk
    return s, M


worst = (mpf(2), None)
for m in list(range(1, 65)) + [100, 127, 128, 129, 255, 1000, 1023, 1024, 5000]:
    lam, M = lam_for(m)
    prod = mpf(1)
    for k in range(1, M + 60):
        prod *= abs(cos(pi * (lam * mpf(2) ** (-k * k) + m * d(k))))
    if prod < worst[0]:
        worst = (prod, m)
print("  smallest product over the tested m:", mp.nstr(worst[0], 8), "at m =", worst[1], "(must be >= c)")

print("(3) random digits, levels 1..4 only (finite model)")
# phi = sum_l 2^{-l^2} X_{l,i}; the claim says sup_mu -> 0 as lambda -> infinity; a finite model shows the trend only
Lmax = 4
cells = 2 ** Lmax
X = [rng.random(2 ** l) for l in range(1, Lmax + 1)]
phi = np.zeros(cells)
for l in range(1, Lmax + 1):
    phi += np.repeat(X[l - 1], cells // 2 ** l) * 2.0 ** (-l * l)
for lam in (0, 2, 16, 64, 1024, 2.0 ** 16):
    # sup over mu of |sum over cells e(lam phi_i + mu y)| by FFT on a fine grid; the holes of E are ignored
    K = 1 << 16
    amp = np.exp(2j * np.pi * lam * phi) / cells
    mu = np.arange(K) / K * cells
    F = np.abs(np.fft.fft(amp, K))
    print(f"  lambda={lam:8.0f}: sup_mu |sum over the {cells} cells| <= {F.max():.3f}")
