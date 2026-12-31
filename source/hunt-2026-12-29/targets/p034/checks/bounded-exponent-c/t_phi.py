"""Second derivation I, steps D-E: the functions phi = kappa0 * Im prod_h (1 + i D^{-1/2} eps_h Re h).
(1) exact coefficients at h in H and |phi| <= 1/2 for H = basis of Z_q^D and for affine images;
(2) q = 2, V = F_2^D: size of the coefficients of phi_1, phi_1 phi_2, phi_1 phi_2 phi_3 for random independent sets,
    and for comparison for a pair with large overlap (H_2 = H_1), where the product is NOT small."""
import math, itertools
import numpy as np
rng = np.random.default_rng(5)
k0 = 1 / (2 * math.sqrt(math.e))
for q, D in [(2, 10), (3, 7), (4, 6), (5, 5), (6, 5)]:
    xs = np.array(list(itertools.product(range(q), repeat=D)))
    eps = rng.choice([-1, 1], size=D)
    ch = np.exp(2j * np.pi * xs / q)               # ch[x, h] = h(x), h = e_1..e_D
    phi = k0 * np.prod(1 + 1j * eps * ch.real / math.sqrt(D), axis=1).imag
    co = (phi[:, None] * np.conj(ch)).mean(axis=0)
    want = (k0 if q == 2 else k0 / 2) * eps / math.sqrt(D)
    print("q=%d D=%d  max|phi|=%.4f (<=1/2)  max deviation of the coefficients at h: %.1e" % (q, D, np.abs(phi).max(), np.abs(co - want).max()))
def fwht(a):
    a = a.copy(); n = len(a); h = 1
    while h < n:
        a = a.reshape(-1, 2, h); a = np.stack([a[:, 0] + a[:, 1], a[:, 0] - a[:, 1]], axis=1).reshape(-1); h *= 2
    return a / n
def par(v):
    v = v.copy()
    for s in (16, 8, 4, 2, 1): v ^= v >> s
    return 1 - 2 * (v & 1)
def indep(D):
    while True:
        H = [int(t) for t in rng.integers(1, 2 ** D, size=D)]
        B = []
        for v in H:
            for b in B: v = min(v, v ^ b)
            if v == 0: break
            B.append(v)
        else: return H
def phi2(H, D, x):
    eps = rng.choice([-1, 1], size=D); P = np.ones(len(x), dtype=complex)
    for h, e in zip(H, eps): P *= 1 + 1j * e * par(x & h) / math.sqrt(D)
    return k0 * P.imag
def ov(H, H2):
    from collections import Counter
    return max(Counter(a ^ b for a in H for b in H2).values())
print("D | ov(H1,H2) | max|c(phi1)| | max|c(phi1 phi2)| | max|c(phi1 phi2 phi3)| | overlap D: max|c(phi1 phi1')|")
for D in (8, 12, 16, 20, 22):
    x = np.arange(2 ** D, dtype=np.int64)
    H1, H2, H3 = [1 << i for i in range(D)], indep(D), indep(D)
    f1, f2, f3 = phi2(H1, D, x), phi2(H2, D, x), phi2(H3, D, x)
    r = [np.abs(fwht(f)).max() for f in (f1, f1 * f2, f1 * f2 * f3)]
    g = phi2(H1, D, x)
    print(D, "|", ov(H1, H2), "| %.4f | %.4f | %.4f |" % tuple(r), "%.4f (same signs: %.4f)" % (np.abs(fwht(f1 * g)).max(), np.abs(fwht(f1 * f1)).max()))
