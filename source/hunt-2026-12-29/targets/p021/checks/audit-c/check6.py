"""Consistency checks (NOT proofs) for the argument "case 2b of Theorem 4 never occurs".

Claim used there: Theta_j = Theta o sigma_j is n x n inner, Theta_j -> M locally uniformly,
M constant, c a unit vector with M c = 0.  Then for every trigonometric polynomial q
   P_+(Theta_j c q) = Theta_j c q - neg_j,   neg_j = sum_{i=1}^N q_{-i} sum_{l<i} (Theta_j c)^(l) z^{l-i},
and ||neg_j||_inf -> 0.

Test: Theta = (b P + (I-P)) diag(1, s), b(z) = z, P a rank-one projection, s(z) = exp(-(1+z)/(1-z));
det Theta = b s is not Carleson-Newman.  sigma_w = kappa_w, w -> 1, Theta o kappa_w -> M = diag(1,0), c = (0,1).

The Taylor coefficients of s(kappa_w(u)) = exp(-t (1+u)/(1-u)), t = (1+w)/(1-w), are computed from the
exact recursion  f_0 = e^{-t},  l f_l = -2t sum_{i=1}^{l} i f_{l-i}  in multiprecision arithmetic.

WARNING (kept on purpose): a first version of this file computed the coefficients by the trapezoidal rule on
2^14 points.  For w close to 1 the function has local frequencies up to ~ t/(2 sin^2(theta/2)) and is
undersampled; the aliasing error looked like a negative part that does not tend to 0.  Part (B) shows this.
"""
import mpmath as mp
import numpy as np

mp.mp.dps = 120


def coeff_s(t, L):
    f = [mp.exp(-t)]
    for l in range(1, L):
        f.append(-2 * t * mp.fsum(i * f[l - i] for i in range(1, l + 1)) / l)
    return f


def coeff_kappa(w, L):
    return [w] + [(1 - w ** 2) * (-w) ** (l - 1) for l in range(1, L)]


def mul(a, b, L):
    return [mp.fsum(a[i] * b[l - i] for i in range(l + 1)) for l in range(L)]


def column_coeffs(w, L):
    """coefficients l < L of Theta(kappa_w(u)) c, c = e_2, as pairs."""
    t = (1 + w) / (1 - w)
    s, x = coeff_s(t, L), coeff_kappa(w, L)
    xs = mul(x, s, L)
    v = (mp.mpf(3) / 5, mp.mpf(4) / 5)
    P = [[v[0] * v[0], v[0] * v[1]], [v[1] * v[0], v[1] * v[1]]]
    return [(P[0][1] * xs[l] - P[0][1] * s[l], P[1][1] * xs[l] + (1 - P[1][1]) * s[l]) for l in range(L)]


print("(A) exact coefficients: bound  sum_{i<=N} (1/i) sum_{l<i} |(Theta_w c)^(l)|  for the sup norm of the negative part, q = q_N")
for N in (4, 16, 64):
    for w in ('0.5', '0.9', '0.99', '0.999', '0.9999'):
        w_ = mp.mpf(w)
        co = [mp.sqrt(a ** 2 + b ** 2) for a, b in column_coeffs(w_, N)]
        bound = mp.fsum(mp.fsum(co[:i]) / i for i in range(1, N + 1))
        print("   N = %3d  w = %-7s  t = %-9s  bound = %s" % (N, w, mp.nstr((1 + w_) / (1 - w_), 6), mp.nstr(bound, 5)))

print("(B) aliasing of the quadrature for the single coefficient l = 0 of s o kappa_w (exact value e^{-t}):")
for w in (0.99, 0.999):
    t = (1 + w) / (1 - w)
    for e in (12, 14, 16, 18, 20, 22):
        n = 1 << e
        z = np.exp(2j * np.pi * (np.arange(n) + 0.5) / n)
        val = np.mean(np.exp(-t * (1 + z) / (1 - z)))
        print("   w = %-6g n = 2^%-2d  |quadrature| = %.3e   exact = %.3e" % (w, e, abs(val), np.exp(-t)))

print("(C) the Riesz projection is unbounded in the sup norm: q_N = sum_{1<=|i|<=N} z^i/i")
z = np.exp(2j * np.pi * np.arange(1 << 14) / (1 << 14))
for N in (4, 16, 64, 256):
    q = sum((z ** i - z ** (-i)) / i for i in range(1, N + 1))
    print("   N = %4d  sup|q_N| = %.4f   P_+ q_N(1) = %.4f" % (N, np.abs(q).max(), sum(1.0 / i for i in range(1, N + 1))))
