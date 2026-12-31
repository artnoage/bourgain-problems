"""An attempt to break Theorem F(a): sets that look like one residue class in every window, but whose modulus or phase changes slowly.

(1) S = {u0+iq : i <= 0} u {u0+i(q+1) : i > 0}, q = round(omega/B): one change of the modulus by 1, about B points on each side in J_1(u0).
(2) S = {round(k sin^2(i/(B sqrt k)))}: the points with tau = i/B, rounded to integers (about 2B points in every window).
In both cases few cosets do not describe S in all windows if B is large. If the norms stayed bounded for B -> infinity (omega/B large),
S would contradict Theorem F(a). (x_{i+1} = x_i + round(omega(x_i)/B) was also tried: its spacing is constant in most windows.)
Compared with a true residue class of the same density (norm of N is 2(k+1)/(k+2)).

N(Lambda) at the point p = u/k:  int_0^1 dq (1/2pi) int |sum_{j in Lambda} (k+1) binom(k,j)(pq)^(j/2)((1-p)(1-q))^((k-j)/2) e^{ija}| da,
computed with j restricted to |tau(j)-tau(u)| <= 7 and q to |tau(q)-tau(p)| <= 9 (the rest is negligible, Lemma 1(a)).
"""
import math
import numpy as np
from scipy.special import gammaln


def Nloc(mask_fn, k, u, nq=160):
    rk = math.sqrt(k)
    tu = rk * math.asin(math.sqrt(u / k))
    T = math.pi / 2 * rk
    lo = k * math.sin(max(tu - 7, 0) / rk) ** 2
    hi = k * math.sin(min(tu + 7, T) / rk) ** 2
    j = np.arange(math.ceil(lo), math.floor(hi) + 1)
    m = mask_fn(j)
    lb = gammaln(k + 1) - gammaln(j + 1.0) - gammaln(k - j + 1.0) + math.log(k + 1)
    a, b = max(tu - 9, 1e-9), min(tu + 9, T - 1e-9)
    xg, wg = np.polynomial.legendre.leggauss(nq)
    t = (xg + 1) / 2 * (b - a) + a
    ph = t / rk
    w = wg * (b - a) / 2 * np.sin(2 * ph) / rk            # dq = sin(2 phi) dphi
    p = u / k
    ex = lb[None, :] + j[None, :] * (0.5 * math.log(p) + np.log(np.sin(ph)))[:, None] \
        + (k - j)[None, :] * (0.5 * math.log(1 - p) + np.log(np.cos(ph)))[:, None]
    A = np.exp(ex) * m[None, :]
    n = 1 << int(math.ceil(math.log2(8 * len(j))))
    return float((w * np.abs(np.fft.fft(A, n, axis=1)).mean(axis=1)).sum())


def grid(k, B, lo, hi):
    x, out = int(lo), []
    while x <= hi:
        out.append(x)
        x += max(1, round(2 * math.sqrt(x * (k - x) / k) / B))
    return np.array(out)


k = 4 * 10 ** 6
u = k // 4                    # here |d omega/d tau| = 1
om = 2 * math.sqrt(u * (k - u) / k)
rk = math.sqrt(k)
print("k =", k, " omega(u) = %.1f" % om)
print("check, full set:", round(Nloc(lambda j: np.ones(len(j)), k, u), 5), " exact:", round(2 * (k + 1) / (k + 2), 5))
for B in (2, 4, 8, 16, 32, 64, 128, 256):
    q = max(2, round(om / B))
    i = np.arange(0, int(12 * om / q))
    S1 = np.concatenate([u - i * q, u + i[1:] * (q + 1)])
    i0 = int(B * (rk * math.asin(math.sqrt(u / k))))
    i = np.arange(i0 - 14 * B, i0 + 14 * B)
    S2 = np.round(k * np.sin(i / (B * rk)) ** 2).astype(int)
    r = []
    for S in (S1, S2):
        r.append(max(Nloc(lambda j: np.isin(j, S).astype(float), k, u + s * om) for s in (0, 0.25, -0.25, 0.5, 1.0, -0.7)))
    print(f"B = {B:4d}  spacing about {om / B:7.1f}   (1) modulus q -> q+1: {r[0]:.4f}    (2) rounded slow grid: {r[1]:.4f}")
