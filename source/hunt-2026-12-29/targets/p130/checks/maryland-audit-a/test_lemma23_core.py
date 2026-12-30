"""Lemmas 2 and 3 in high precision (mpmath).
nu_eps from (2.6) is compared with (1/pi) int chi_E; delta_eps by the fixed point; w_eps; determinant ratio."""
import mpmath as mp, random, itertools, sys
mp.mp.dps = 50
pi = mp.pi

def ts(d, K):
    c = [2 * mp.cos(2 * pi * mp.mpf(k) / K) for k in range(K)]
    if d == 1:
        return c
    # d = 2: use multiplicities of sums (K^2 values)
    return [a + b for a in c for b in c]

class L:
    def __init__(s, d, eps, K):
        s.d, s.eps, s.t = d, mp.mpf(eps), ts(d, K)
        s.n = len(s.t)
    # nu_eps by the explicit s-integral of (2.6): do the integral over s in closed form through arccot (complex phi allowed)
    def nu(s, phi):
        """(1/pi) int chi_E dk with E = tan(pi phi), written without poles:
        2i arccot h = log((h+i)/(h-i)).  With h = eps t - tan: (h+i)/(h-i) = -e^{2 pi i phi} * (1 + eps t c e^{-i pi phi}/i ... ) / ( ... )"""
        S, C = mp.sin(pi * phi), mp.cos(pi * phi)
        em, ep = mp.e ** (-1j * pi * phi), mp.e ** (1j * pi * phi)
        r = mp.mpf(0)
        for t in s.t:
            x = s.eps * t * C
            # h + i = (x - S + iC)/C = (x + i e^{i pi phi})/C ; h - i = (x - S - iC)/C = (x - i e^{-i pi phi})/C
            # chi = arccot(h) - arccot(-E) = (1/2i) log[ (1 + x/(i ep)) / (1 - x/(i em)) ]
            r += (mp.log(1 + x / (1j * ep)) - mp.log(1 - x / (1j * em))) / 2j
        return r / s.n / pi
    def nu26(s, phi, Q=24):
        """formula (2.6) with Gauss-Legendre in s"""
        S, C = mp.sin(pi * phi), mp.cos(pi * phi)
        xs, ws = GL
        r = mp.mpf(0)
        for t in s.t:
            for x, w in zip(xs, ws):
                r += w * x * t ** 2 * (2 * S - x * s.eps * t * C) / (1 - 2 * x * s.eps * t * S * C + x ** 2 * s.eps ** 2 * t ** 2 * C ** 2)
        return -s.eps ** 2 * C ** 3 / pi * r / s.n
    def delta(s, phi):
        ph = phi
        for _ in range(200):
            new = phi - s.nu(ph)
            if abs(new - ph) < mp.mpf(10) ** (-45):
                ph = new; break
            ph = new
        de = ph - phi
        return mp.re(de) if mp.im(phi) == 0 else de
    def lam(s, phi):
        return mp.tan(pi * (phi + s.delta(phi)))
    def w(s, phi):
        """w_eps(phi) for real phi (not a pole) through derivatives of N"""
        E = s.lam(phi)
        N1 = sum(1 / (1 + (s.eps * t - E) ** 2) for t in s.t) / s.n / pi
        N2 = sum(2 * (s.eps * t - E) / (1 + (s.eps * t - E) ** 2) ** 2 for t in s.t) / s.n / pi
        d1 = 1 / N1
        d2 = -N2 / N1 ** 3
        c3 = mp.cos(pi * phi) ** 3
        return [c3, c3 * E, c3 * d1, c3 * d2]

GL = None
def gauss(n):
    import numpy as np
    x, w = np.polynomial.legendre.leggauss(n)
    X, W = [], []
    for xi, wi in zip(x, w):
        # polish roots
        z = mp.findroot(lambda y: mp.legendre(n, y), mp.mpf(xi))
        dp = n * (z * mp.legendre(n, z) - mp.legendre(n - 1, z)) / (z ** 2 - 1)
        X.append((z + 1) / 2); W.append(1 / ((1 - z ** 2) * dp ** 2))
    return X, W
GL = None

