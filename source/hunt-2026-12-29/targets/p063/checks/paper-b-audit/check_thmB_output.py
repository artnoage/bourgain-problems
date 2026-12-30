"""Illustration for (6.10) in the proof of Theorem B (not a proof).

One level of the construction: E = [0,1], w = 1_[0,1], phi(y) = v(y)/(r p),
v(y) = floor(p {q y})^2 mod p.  The text claims
    T_w(f,g)(x) - I_0 c(-q x) -> 0 in L^1[0,1],   c(t) = e(floor(p {t})^2 / p),
for f(u) = e(r u) d(u), g(z) = e(-r z) d(z), d(u) = K^{1/2} 1[{q u} < 1/K], K = k p.
T_w(f,g)(x) is computed exactly up to the replacement of d(x+y+phi(y)) by d(x+y)
(this replacement is estimated in the text): the integrand is then piecewise constant in y.
Second output: the largest Fourier coefficient of x -> c(-q x) times p^{1/2} (Gauss sums).
"""
import numpy as np


def e(t):
    return np.exp(2j * np.pi * t)


def T(x, p, q, k):
    """int_0^1 e(v(y)/p) d(x+y)^2 dy, exactly: d(x+y)^2 = K on the q arcs {q(x+y)} < 1/K."""
    K = k * p
    tot = 0j
    # q y = -q x + theta + integer, 0 <= theta < 1/K, y in [0,1]
    # as function of theta the value v changes at most once on [0, 1/K)
    base = (-q * x) % 1.0
    frac = (p * base) % 1.0
    cut = min((1.0 - frac) / p, 1.0 / K)  # theta < cut: same step as at base
    j0 = int(np.floor(p * base)) % p
    j1 = (j0 + 1) % p
    # by periodicity the q arcs give the same value; boundary arcs are glued because q is an integer
    tot = K * (cut * e(j0 * j0 % p / p) + (1.0 / K - cut) * e(j1 * j1 % p / p))
    return tot


rng = np.random.default_rng(0)
for p, q, k in ((17, 2, 1), (257, 8, 2), (4099, 64, 4), (65537, 1024, 8), (1000003, 4096, 16)):
    xs = rng.random(20000)
    err = 0.0
    for x in xs:
        base = (-q * x) % 1.0
        j = int(np.floor(p * base)) % p
        err += abs(T(x, p, q, k) - e(j * j % p / p))
    j = np.arange(p, dtype=np.int64)
    co = np.abs(np.fft.fft(e((j * j % p) / p))) / p
    print("p=%8d q=%5d k=%2d  mean |T - I0 c(-qx)| = %.4f  (bound 2/k = %.3f)   p^(1/2) max|coef| = %.4f"
          % (p, q, k, err / len(xs), 2.0 / k, np.sqrt(p) * co.max()))
