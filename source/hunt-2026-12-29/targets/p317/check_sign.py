"""Rational interval certificate for Lemma A.3 of the paper
"The constant 2/pi in Pleijel's nodal domain theorem on general plane domains".

Usage:  python3 check_sign.py              (Python standard library only)

Claim.  For 0 <= t = x^2 <= 1 and s = sqrt(y) > 0:
    j > 0,  the two non-constant coefficients of M are > 0,  V0, V1, V2 > 0,  and
    (1+s^2) W M - d R(s)^2 = sum_{i=2}^{10} b_i s^i   with   b_3, b_5, b_7, b_9 <= 0
    and  C_i = b_{2i} + (b_{2i-1} + b_{2i+1})/2 > 0,  i = 1,...,5   (b_1 = b_11 = 0).

Method.  |x| runs through the 32 intervals [n/32, (n+1)/32].  All arithmetic is
interval arithmetic with exact rational end points (fractions.Fraction), so there is
no rounding.  z, alpha, eta are enclosed by (A.8), pi by a proved rational bound.
"""

import sys
from fractions import Fraction as Fr


# ---------------------------------------------------------------- intervals
class I:
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi=None):
        self.lo = Fr(lo)
        self.hi = Fr(lo if hi is None else hi)
        assert self.lo <= self.hi

    def __add__(s, o):
        o = iv(o)
        return I(s.lo + o.lo, s.hi + o.hi)
    __radd__ = __add__

    def __neg__(s):
        return I(-s.hi, -s.lo)

    def __sub__(s, o):
        return s + (-iv(o))

    def __rsub__(s, o):
        return iv(o) - s

    def __mul__(s, o):
        o = iv(o)
        c = (s.lo * o.lo, s.lo * o.hi, s.hi * o.lo, s.hi * o.hi)
        return I(min(c), max(c))
    __rmul__ = __mul__

    def over(s, o):
        """quotient by a positive interval"""
        o = iv(o)
        assert o.lo > 0
        return s * I(1 / o.hi, 1 / o.lo)

    def power(s, n):
        """n-th power of a nonnegative interval"""
        assert s.lo >= 0
        return I(s.lo**n, s.hi**n)

    def modulus(s):
        lo = Fr(0) if s.lo <= 0 <= s.hi else min(abs(s.lo), abs(s.hi))
        return I(lo, max(abs(s.lo), abs(s.hi)))


def iv(v):
    return v if isinstance(v, I) else I(v)


def polymul(p, q):
    out = [I(0) for _ in range(len(p) + len(q) - 1)]
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] = out[i + j] + a * b
    return out


# ---------------------------------------------------------------- pi
def arctan_bounds(x, terms):
    """partial sums of the alternating series of arctan(x), 0 < x < 1"""
    s, sums = Fr(0), []
    for n in range(terms):
        s += Fr((-1)**n, 2 * n + 1) * x**(2 * n + 1)
        sums.append(s)
    return min(sums[-2:]), max(sums[-2:])


def pi_interval():
    a, b = arctan_bounds(Fr(1, 5), 7), arctan_bounds(Fr(1, 239), 4)
    lo, hi = 16 * a[0] - 4 * b[1], 16 * a[1] - 4 * b[0]
    box = I(Fr(314159, 100000), Fr(314160, 100000))
    assert box.lo < lo and hi < box.hi
    return box


# ---------------------------------------------------------------- one interval
def bounds(ax, pi, k):
    t = ax.power(2)
    q, d = 1 + t, (1 - t) * Fr(1, 2)
    sigma = 4 - pi

    # end point values (A.7)
    z0, z1, dz = 2 * pi - 6, sigma * Fr(1, 2), 6 * pi - Fr(56, 3)
    a0, a1, da = 20 - 6 * pi, I(Fr(4, 3)), Fr(208, 3) - 22 * pi
    e0, e1 = Fr(40, 3) - 4 * pi, Fr(16, 3) - Fr(3, 2) * pi

    # enclosures (A.8)
    z = I((z0 + t * (z1 - z0)).lo, min(z1.hi, (z0 + t * dz).hi))
    al = I((a0 + t * (a1 - a0)).lo, min(a1.hi, (a0 + t * da).hi))
    eta = I(max(e1.lo, (e0 - t).lo), e0.hi)
    m, beta = q * z, 2 - z

    zq = z.over(q)
    j0 = 2 + al + (1 - 3 * t) * zq
    t2 = t.power(2)
    v = 6 * t2 - 2 * t - 1
    g = 2 + 3 * (1 + 5 * t) * zq + (2 - 4 * t) * eta
    c = al + Fr(3, 2) * k * (1 - t2)
    W = [c,
         al + g - j0 + k * (Fr(1, 2) * (-9 * t2 + 18 * t - 15) - v),
         g - j0 + k * (3 * t2 - t - 2 - 2 * v)]
    M = [d * c,
         2 * sigma - 2 * k * q.power(3),
         sigma + m + Fr(1, 4) * k * q * (t2 + 14 * t + 1)]
    V = [c,
         2 * beta + k * (2 * t2 - 9 * t - 9),
         2 * beta - al + Fr(1, 2) * k * (7 * t2 + 6 * t + 3)]
    L1 = (ax * (2 * eta - k * (19 * t + 13))).modulus()
    L2 = (ax * (2 * eta - k * (7 * t + 1))).modulus()

    first = [(j0 + k * v).lo, M[1].lo, M[2].lo, V[0].lo, V[1].lo, V[2].lo]

    zero = I(0)
    WM = polymul(W, M)                          # degree 4 in y
    left = [zero] * 11
    for i, p in enumerate(WM):                  # times (1 + s^2), y = s^2
        left[2 * i] = left[2 * i] + p
        left[2 * i + 2] = left[2 * i + 2] + p
    R = [V[0], zero, V[1], L1, V[2], L2]
    R2 = polymul(R, R)
    b = [left[i] - d * R2[i] for i in range(11)] + [zero]
    b[0] = b[1] = zero                          # exact: c*(d c) - d c^2 = 0
    assert all(b[i].hi <= 0 for i in (3, 5, 7, 9))
    C = [(b[2 * i] + Fr(1, 2) * (b[2 * i - 1] + b[2 * i + 1])).lo for i in range(1, 6)]
    return first, C


def main():
    pi = pi_interval()
    k, n = Fr(2, 25), 32
    rows = [bounds(I(Fr(i, n), Fr(i + 1, n)), pi, k) for i in range(n)]
    first = [min(col) for col in zip(*[r[0] for r in rows])]
    C = [min(col) for col in zip(*[r[1] for r in rows])]
    down = lambda f: "%.4f" % (int(10**4 * f) / 10**4)        # f > 0, rounded down
    ok = min(first + C) > 0
    print("lower bounds over 0 <= |x| <= 1 (rounded down)")
    print("  j, M_1, M_2, V_0, V_1, V_2 :", "  ".join(down(f) for f in first))
    print("  C_1, ..., C_5              :", "  ".join(down(f) for f in C))
    control = min(min(bounds(I(Fr(i, n), Fr(i + 1, n)), pi, Fr(0))[1]) for i in range(n))
    print("control: with kappa = 0 the smallest C_i bound is %.4f (< 0: fails)" % float(control))
    print("CERTIFICATE COMPLETE" if ok else "FAILURE")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
