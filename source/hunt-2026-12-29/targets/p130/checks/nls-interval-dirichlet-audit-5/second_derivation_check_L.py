"""Exact rational check of the exponents in my second derivation of Lemma 8.1 (NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.audited.md) and of the window for n_2.

x = m_n, y = x^- = m_{n-1}, z = x' = m_{n'}, m0 = 1 (homogeneous of degree 1 up to additive constants).
All functions are piecewise linear, so the minimum over a polytope is attained at a vertex; the vertices are enumerated
exactly with fractions.
"""
from fractions import Fraction as F
import itertools

g, mu = F(1, 10 ** 4), F(1, 10 ** 3)
tau = F(2, 10 ** 7)                       # |j|^q <= 2^{tau x} for close modes


def Sstar(x, m0): return max(F(6, 10) * m0 + F(11, 10) * x, F(14, 10) * x)
def SE(z, m0): return 2 * Sstar(z, m0) - F(108, 100) * z
def SV(z, m0): return F(159998, 100000) * z + F(98, 100) * m0


def S1prime(S, nu, x, y, z, m0):
    gain = max(F(0), F(99, 100) * y - F(101, 100) * z)
    return S(z, m0) + F(nu - 2, 2) * gain - (F(101, 100) * x - F(99, 100) * y) - (nu + 2) * g * x - F(nu, 2) * tau * x


def S2(S, nu, x, y, z, m0):                # all nu kappa-letters, h in a mirrored pair
    gain = max(F(0), F(99, 100) * y - F(101, 100) * z) / 2
    return S(z, m0) + F(101, 100) * z - (F(101, 100) + 2 * g + tau) * x + nu * (gain - 2 * g * x)


def minimum(fun, S, nu, xlo, xhi, kinks_z):
    """min over x in [xlo,xhi], z in [m0,y] of fun - S_*(x) - 0.05x with m0 = 1, y = x/(1+mu) ; piecewise linear."""
    best = None
    xs = {xlo, xhi, F(2)} | {F(2) * (1 + mu)}
    xs = {t for t in xs if xlo <= t <= xhi}
    # break points of z: 1, y, 2 (kink of S_*), 0.99y/1.01
    cand = set()
    for x in xs:
        y = x / (1 + mu)
        for z in (F(1), y, F(2), F(99, 101) * y):
            if 1 <= z <= y:
                cand.add((x, z))
    # break points in x where two z-break lines cross
    for z0 in (F(1), F(2)):
        for c in (F(1), F(99, 101)):
            x = z0 * (1 + mu) / c
            if xlo <= x <= xhi:
                y = x / (1 + mu)
                for z in (F(1), y, F(2), F(99, 101) * y):
                    if 1 <= z <= y:
                        cand.add((x, z))
    for x, z in cand:
        y = x / (1 + mu)
        v = (fun(S, nu, x, y, z, F(1)) - Sstar(x, F(1)) - F(5, 100) * x)
        if best is None or v / x < best[0]:
            best = (v / x, x, z)
    return best


for nu, xhi in ((4, F(2103, 1000)), (6, F(10 ** 6))):
    for name, S in (('S_E', SE), ('S_V', SV)):
        for fn, nm in ((S1prime, "S_1'"), (S2, 'S_2 ')):
            b = minimum(fn, S, nu, F(1), xhi, None)
            print("nu=%d %s %s : min (S - S_* - 0.05x)/x = %.5f at x=%.4f m0, x'=%.4f m0   %s"
                  % (nu, name, nm, float(b[0]), float(b[1]), float(b[2]), 'OK' if b[0] > F(-1, 100) and b[0] > 0 else 'FAIL'))

print()
print("window for n_2 (m0 = 1, y = x^- = x/1.001):")
thr_good = lambda x: Sstar(x, F(1)) - F(3, 100) * x        # r_n <= 2^{-s(S_* - 0.03x)} is the good box
thr_56b = lambda x: Sstar(x, F(1)) + F(3, 100) * x
thr_strong = lambda x: Sstar(x, F(1)) + F(2, 100) * x


def P0(x):
    y = x / (1 + mu)
    e1 = F(2) * F(99, 100) * y + F(99, 100) - (F(101, 100) + 2 * g + tau) * x      # four weak letters + two small ones against the unit
    e2 = F(99, 100) * y + F(99, 100)                                               # unit cancels two weak letters
    e3 = F(198, 100) * y
    return min(e1, e2, e3)


def EV(x):
    # old E', V' for nu=4: smallest value of S' + gain - loss over n'
    y = x / (1 + mu)
    vals = []
    for S in (SE, SV):
        for z in (F(1), y, F(2), F(99, 101) * y):
            if 1 <= z <= y:
                vals += [S1prime(S, 4, x, y, z, F(1)), S2(S, 4, x, y, z, F(1))]
    return min(vals)


def cross(fun, thr, lo, hi):
    lo, hi = F(lo), F(hi)
    for _ in range(60):
        mid = (lo + hi) / 2
        if fun(mid) >= thr(mid):
            lo = mid
        else:
            hi = mid
    return float(lo)


print(" P_0-quadruples reach S_*+0.03x up to x = %.5f m0 ; the good level S_*-0.03x up to x = %.5f m0"
      % (cross(P0, thr_56b, 2, 4), cross(P0, thr_good, 2, 4)))
print(" E',V'-quadruples reach S_*+0.05x up to x = %.5f m0" % cross(EV, lambda x: Sstar(x, F(1)) + F(5, 100) * x, 2, 4))
for x in (F(21, 10), F(2103, 1000)):
    print(" x=%.4f: P_0 exponent %.5f, E'/V' exponent %.5f, S_*+0.03x = %.5f, S_*+0.02x = %.5f, good level %.5f"
          % (float(x), float(P0(x)), float(EV(x)), float(thr_56b(x)), float(thr_strong(x)), float(thr_good(x))))
# lower end: Lemma 6.5.  own actions of the four modes: a_a <= 2^{-0.99 x^-} a^{..}; compare with b^2 A^2 a^{-4}, chi_{n+1}
# log2 A = -0.99 m0.  need 2*0.99*1 < 0.99 x^- (own actions), and 1.98 m0 < (1-mu/8)(1+mu) x (chi_{n+1})
print(" Lemma 6.5: A^2 >> 2^{-0.99 x^-} for x > %.5f m0 ; A^2 >> chi_{n+1} for x > %.5f m0"
      % (float(F(2) * (1 + mu)), float(F(198, 100) / ((1 - mu / 8) * (1 + mu)))))
