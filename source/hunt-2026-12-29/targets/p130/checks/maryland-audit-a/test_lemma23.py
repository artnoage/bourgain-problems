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
        return ph - phi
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
GL = gauss(24)

random.seed(5)
print("== formula (2.6) against (1/pi) int chi; bound of delta/eps^2; symmetry; delta(1/2)=0")
for d, eps, K in [(1, '0.05', 32), (1, '-0.05', 32), (1, '0.12', 48), (2, '0.05', 20), (2, '-0.05', 20)]:
    l = L(d, eps, K)
    e1 = 0; mx = 0; per = 0
    for _ in range(6):
        phi = mp.mpf(random.uniform(-0.5, 0.5)) + 1j * mp.mpf(random.uniform(-0.45, 0.45))
        a = l.nu(phi); b = l.nu26(phi)
        e1 = max(e1, abs(a - b))
        de = l.delta(phi)
        per = max(per, abs(l.delta(phi + 1) - de), abs(l.delta(mp.conj(phi)) - mp.conj(de)))
        mx = max(mx, abs(de) / l.eps ** 2)
    print(f"d={d} eps={eps}: |nu-(2.6)| {mp.nstr(e1,3)}, sup|delta|/eps^2 on samples with |Im|<0.45: {mp.nstr(mx,5)}, periodicity/reality {mp.nstr(per,3)}, "
          f"delta(1/2)={mp.nstr(abs(l.delta(mp.mpf(1)/2)),3)}, delta(1/2+x)/x^3 at x=1e-3: {mp.nstr(l.delta(mp.mpf(1)/2+mp.mpf('1e-3'))/mp.mpf('1e-9'),6)}")

print("== Lemma 3: min of |det| / (pi^3 prod |sin|) (claimed >= 1; for eps=0 it is 2)")
def ratio(l, ph):
    W = mp.matrix([l.w(p) for p in ph])
    D = mp.det(W)
    S = mp.mpf(1)
    for i in range(4):
        for j in range(i + 1, 4):
            S *= mp.sin(pi * (ph[j] - ph[i]))
    return D / S / pi ** 3, max(mp.sqrt(sum(x ** 2 for x in l.w(p))) for p in ph)

for d, eps, K in [(1, '0', 8), (1, '0.05', 32), (1, '-0.05', 32), (1, '0.12', 48), (1, '0.25', 96), (2, '0.05', 20), (2, '-0.1', 28)]:
    l = L(d, eps, K)
    lo, hi, mw = mp.inf, -mp.inf, 0
    for trial in range(60 if d == 1 else 24):
        kind = trial % 6
        base = mp.mpf(random.random())
        if kind == 0:
            ph = [mp.mpf(random.random()) for _ in range(4)]
        elif kind == 1:                     # all four close
            h = mp.mpf(10) ** (-random.randint(2, 8)); ph = [base + h * mp.mpf(random.random()) for _ in range(4)]
        elif kind == 2:                     # two close pairs
            h = mp.mpf(10) ** (-random.randint(2, 10)); b2 = mp.mpf(random.random())
            ph = [base, base + h, b2, b2 + h * mp.mpf('1.3')]
        elif kind == 3:                     # close to the pole
            h = mp.mpf(10) ** (-random.randint(2, 8)); ph = [mp.mpf(1) / 2 + h * mp.mpf(random.uniform(-1, 1)) for _ in range(4)]
        elif kind == 4:                     # one very near the pole, others random
            h = mp.mpf(10) ** (-random.randint(2, 10)); ph = [mp.mpf(1) / 2 + h] + [mp.mpf(random.random()) for _ in range(3)]
        else:                               # differences close to integers
            h = mp.mpf(10) ** (-random.randint(2, 8)); ph = [base, base + 1 + h, base - 2 - 2 * h, base + mp.mpf(random.random())]
        r, m = ratio(l, ph)
        lo, hi, mw = min(lo, r), max(hi, r), max(mw, m)
    print(f"d={d} eps={eps}: det/(pi^3 prod sin) in [{mp.nstr(lo,8)}, {mp.nstr(hi,8)}], max|w| {mp.nstr(mw,6)}")
sys.stdout.flush()
