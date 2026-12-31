"""Numerical plausibility test of Theorem F (not a proof; double precision).

The orthogonal projection of C(dB_2) onto E_Lambda has the norm
  N(Lambda) = sup_p int_0^1 dq (1/2pi) int |sum_{j in Lambda} (k+1) binom(k,j) (pq)^(j/2) ((1-p)(1-q))^((k-j)/2) e^{ij a}| da,
and ||P_Lambda|| <= N(Lambda) <= 2 ||P_Lambda|| (restriction to H_k; composition with the projection onto H_k of norm < 2).
The supremum over p is sampled at up to 55 points: 25 equidistant angles and up to 15 points u = pk <= 50 at each end.
"""
import math
import numpy as np

lg = np.vectorize(math.lgamma)


def N(mask, k, ps=25, nq=None):
    j = np.arange(k + 1)
    lb = math.lgamma(k + 1) - lg(j + 1.0) - lg(k - j + 1.0) + math.log(k + 1)
    nq = nq or int(60 + 14 * math.sqrt(k))
    n = 1 << int(math.ceil(math.log2(4 * (k + 1))))
    # tau-grid for p, Gauss-Legendre in the angle phi for q = sin^2 phi, dq = sin(2 phi) dphi
    xg, wg = np.polynomial.legendre.leggauss(nq)
    phi = (xg + 1) * math.pi / 4
    w = wg * math.pi / 4 * np.sin(2 * phi)
    ls, lc = np.log(np.sin(phi)), np.log(np.cos(phi))
    best = 0.0
    ends = [math.asin(math.sqrt(u / k)) for u in (0.3, 0.7, 1, 2, 3, 4, 5, 6, 8, 9.5, 11, 14, 20, 30, 50) if u < k / 2]
    for th in list(np.linspace(0, math.pi / 2, ps + 2)[1:-1]) + ends + [math.pi / 2 - e for e in ends]:
        lp, lq = math.log(math.sin(th)), math.log(math.cos(th))
        a = np.exp(lb[None, :] + j[None, :] * (lp + ls[:, None]) + (k - j)[None, :] * (lq + lc[:, None])) * mask[None, :]
        val = np.abs(np.fft.fft(a, n, axis=1)).mean(axis=1)
        best = max(best, float((w * val).sum()))
    return best


def sets(k):
    j = np.arange(k + 1)
    sq = np.zeros(k + 1)
    sq[[i * i for i in range(math.isqrt(k) + 1)]] = 1
    even = (j % 2 == 0) * 1.0
    three = (j % 3 == 1) * 1.0
    full = np.ones(k + 1)
    half = (j <= k // 2) * 1.0
    mix = np.where(j <= k // 2, j % 2 == 0, j % 2 == 1) * 1.0
    j0 = 9
    end = np.where(j <= j0, j % 2 == 0, j % 2 == 1) * 1.0
    comb = ((j % 2 == 0) & (j % 6 != 4)) * 1.0
    combsq = np.clip(np.where(sq > 0, 1 - comb, comb), 0, 1)
    dens = np.where(j <= k // 2, j % 2 == 0, j % 3 == 0) * 1.0
    return {"full (exact 2(k+1)/(k+2))": full, "even": even, "1 mod 3": three, "squares": sq,
            "even minus 4 mod 6": comb, "the same, changed at squares": combsq,
            "even / odd, switch at j = 9": end,
            "j <= k/2": half, "even / odd, switch at k/2": mix, "even / 0 mod 3, switch at k/2": dens}


ks = [30, 100, 300, 1000, 3000]
rows = {}
for k in ks:
    for name, m in sets(k).items():
        rows.setdefault(name, []).append(N(m, k))
print("k =".ljust(34), *[f"{k:8d}" for k in ks])
for name, v in rows.items():
    print(name.ljust(34), *[f"{x:8.4f}" for x in v])
print("exact for the full set".ljust(34), *[f"{2 * (k + 1) / (k + 2):8.4f}" for k in ks])

# Lemma 5 with squares: sup_u sum_j G(j^2,u)
def supG(k):
    js = np.array([i * i for i in range(math.isqrt(k) + 1)], float)
    us = k * np.sin(np.linspace(0, math.pi / 2, 4001)[1:-1]) ** 2
    s = np.zeros_like(us)
    for x in js:
        t = 0.0
        if x > 0:
            t = t + x / 2 * np.log(us / x)
        if x < k:
            t = t + (k - x) / 2 * np.log((k - us) / (k - x))
        s += np.exp(t)
    return s.max()


print("sup_u sum G(j^2,u):", [round(float(supG(k)), 4) for k in (10**2, 10**3, 10**4, 10**5, 10**6)])
mx = 0
for k in range(1, 4000, 7):
    sq = np.array([i * i for i in range(math.isqrt(k) + 1)], float)
    x = np.linspace(0, k, 801)
    om = 2 * np.sqrt(x * (k - x) / k)
    mx = max(mx, int(((sq[None, :] >= (x - om)[:, None] - 1e-12) & (sq[None, :] <= (x + om)[:, None] + 1e-12)).sum(axis=1).max()))
print("max number of squares in a window J_1(x):", mx)
