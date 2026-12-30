"""Exact check of the algebraic identities in Appendix A of the paper
"The constant 2/pi in Pleijel's nodal domain theorem on general plane domains".

Usage:  python3 check_identity.py          (needs sympy; a few seconds)

Part 1 (this is the part used in the proof of Lemma A.2).
    x, y, z, alpha, kappa are independent indeterminates over the rational
    numbers.  t = x^2, q = 1+t, d = (1-t)/2, r = 1+y.  The functions m and sigma
    are m = q z and sigma = q z + d alpha, which is the definition of alpha.
    The derivation "x-derivative" is the partial derivative in x together with
        x z_x     = 2 - alpha - z (3-t)/q ,
        x alpha_x = 2t (alpha/2 - z - q z') / d ,     2 t z' = x z_x ;
    these are (A.5) of the paper; the second one says that sigma is constant.
    With the formulas (A.11)-(A.15) as printed, the program verifies the eight
    identities (A.26), (A.27) by exact arithmetic in the field of rational functions
    Q(x, y, z, alpha, kappa).

Part 2 (an independent test, not used in the proof).
    At random rational jets of u the divergence of J and of K is computed from
    the definitions (A.16), (A.17) by exact first order (dual number) arithmetic,
    without the formula (A.24).  It is compared with the right hand sides of
    (A.28) and of (A.19).

Part 3 (control).  One coefficient is changed; the identities must then fail.
"""

import random
import sys
from fractions import Fraction as Fr

from sympy import QQ
from sympy.polys.fields import field

# --------------------------------------------------------------------------
# Part 1
# --------------------------------------------------------------------------

K, x, y, z, al, ka = field("x,y,z,alpha,kappa", QQ)
t = x**2
q, d, r = 1 + t, (1 - t) / 2, 1 + y

XZX = 2 - al - z * (3 - t) / q                    # x z_x = 2 t z'
ZP = XZX / (2 * t)                                # z'
XALX = 2 * t * (al / 2 - z - q * ZP) / d          # x alpha_x = 2 t alpha'


def dx(f):
    """x-derivative; z and alpha are functions of t = x^2."""
    return f.diff(x) + (XZX / x) * f.diff(z) + (XALX / x) * f.diff(al)


def dy(f):
    return f.diff(y)


def coefficients(change=0):
    """The functions (A.11)-(A.15); 'change' alters one coefficient."""
    m = q * z
    sigma = q * z + d * al
    beta = 2 - z
    eta = (al + 3 * z - 2) / t
    a = (x * (1 + (1 - al / 2) * y / r)
         + ka * x * y * q * ((4 * t + 2) * y + 3 * t - 3) / (4 * r**2))
    b = (3 + (1 - al / 2 - z) * y / r
         + ka * y * ((8 * t**2 + 4 * t) * y + 11 * t**2 + 6 * t - 1) / (4 * r**2))
    A = (-(al + beta * y) / r**2
         - ka * ((2 * t**2 - t - 1) * y**2 - (t**2 + (9 + change) * t + 6) * y
                 + 3 - 3 * t**2) / (2 * r**3))
    B = (-x * eta / r**2
         + ka * x * ((7 * t + 1) * y + 15 * t + 9) / (2 * r**3))
    h = sigma - m / r + ka * (q**3 / r**2 - q * (q**2 + 12 * t) / (4 * r))
    return a, b, A, B, h, m, sigma, beta, eta


def polynomials(m, sigma, beta, eta):
    j0 = 2 + al + (1 - 3 * t) * z / q
    v = 6 * t**2 - 2 * t - 1
    g = 2 + 3 * z * (1 + 5 * t) / q + (2 - 4 * t) * eta
    c = al + 3 * ka * (1 - t**2) / 2
    W = (c + (al + g - j0 + ka * ((-9 * t**2 + 18 * t - 15) / 2 - v)) * y
         + (g - j0 + ka * (3 * t**2 - t - 2 - 2 * v)) * y**2)
    M = (d * c + (2 * sigma - 2 * ka * q**3) * y
         + (sigma + m + ka * q * (t**2 + 14 * t + 1) / 4) * y**2)
    V = (c + (2 * beta + ka * (2 * t**2 - 9 * t - 9)) * y
         + (2 * beta - al + ka * (7 * t**2 + 6 * t + 3) / 2) * y**2)
    T = (x * y * (2 * eta - ka * (19 * t + 13))
         + x * y**2 * (2 * eta - ka * (7 * t + 1)))
    return j0 + ka * v, W, M, V, T


def bracket(f, s):
    return -(s * f + x * dx(f)) / 2 - r * dy(f)


def residuals(change=0):
    a, b, A, B, h, m, sigma, beta, eta = coefficients(change)
    j, WW, MM, VV, TT = polynomials(m, sigma, beta, eta)
    F = y * h / r
    G0 = (1 - x * a + d * dx(a) + 2 * x * y * bracket(a, 1)
          + (y - d) * b + x * y * dx(b) + 2 * y * d * bracket(b, 2))
    G1 = (2 * bracket(a, 1) + dx(b) - 2 * x * A + d * dx(A)
          + 2 * x * y * bracket(A, 4)
          + (y - 2 * d) * B + x * y * dx(B) + 2 * y * d * bracket(B, 5))
    G2 = 2 * bracket(A, 4) + dx(B) - A / y
    U = A + y * dy(A)
    T = y * dy(B)
    E0 = 4 * y * dy(a) + 2 * y * d * B + dx(F)
    E1 = 4 * y * dy(b) - 2 * d * A - 4 * x * y * B + 2 * bracket(F, 0)
    return {
        "G0": G0, "G1": G1, "E0": E0, "E1": E1,
        "G2 - j/r - W/(y r^3)": G2 - j / r - WW / (y * r**3),
        "F_y - M/r^4": dy(F) - MM / r**4,
        "U + V/r^4": U + VV / r**4,
        "T - T/r^4": T - TT / r**4,
        "d(sigma)/dx": dx(sigma),
        "j0 - (4 - 2 (t z)')": (2 + al + (1 - 3 * t) * z / q) - (4 - 2 * (z + t * ZP)),
    }


# --------------------------------------------------------------------------
# Part 2: exact dual numbers over the Gaussian rationals
# --------------------------------------------------------------------------

class G:
    """Gaussian rational."""
    __slots__ = ("a", "b")

    def __init__(self, a, b=0):
        self.a, self.b = Fr(a), Fr(b)

    def __add__(s, o):
        o = gg(o)
        return G(s.a + o.a, s.b + o.b)
    __radd__ = __add__

    def __neg__(s):
        return G(-s.a, -s.b)

    def __sub__(s, o):
        return s + (-gg(o))

    def __rsub__(s, o):
        return gg(o) - s

    def __mul__(s, o):
        o = gg(o)
        return G(s.a * o.a - s.b * o.b, s.a * o.b + s.b * o.a)
    __rmul__ = __mul__

    def conj(s):
        return G(s.a, -s.b)

    def __truediv__(s, o):
        o = gg(o)
        n = o.a**2 + o.b**2
        return s * G(o.a / n, -o.b / n)

    def __rtruediv__(s, o):
        return gg(o) / s


def gg(v):
    return v if isinstance(v, G) else G(v)


class Du:
    """f + e f' with e^2 = 0; f, f' Gaussian rationals."""
    __slots__ = ("f", "g")

    def __init__(self, f, g=0):
        self.f, self.g = gg(f), gg(g)

    def __add__(s, o):
        o = du(o)
        return Du(s.f + o.f, s.g + o.g)
    __radd__ = __add__

    def __neg__(s):
        return Du(-s.f, -s.g)

    def __sub__(s, o):
        return s + (-du(o))

    def __rsub__(s, o):
        return du(o) - s

    def __mul__(s, o):
        o = du(o)
        return Du(s.f * o.f, s.f * o.g + s.g * o.f)
    __rmul__ = __mul__

    def __truediv__(s, o):
        o = du(o)
        return Du(s.f / o.f, (s.g * o.f - s.f * o.g) / (o.f * o.f))

    def __rtruediv__(s, o):
        return du(o) / s

    def __pow__(s, n):
        out = Du(1)
        for _ in range(n):
            out = out * s
        return out

    def conj(s):
        return Du(s.f.conj(), s.g.conj())


def du(v):
    return v if isinstance(v, Du) else Du(v)


KAPPA = Fr(2, 25)


def fields_JK(u, P, Q, R, S, zval, alval, direction):
    """J and K with their derivative in direction 1 or 2.  S = D^4 u."""
    # D = d1 - i d2, Dbar = d1 + i d2; Dbar P = -u, Dbar Q = -P, Dbar R = -Q.
    def deriv(Df, Dbarf):
        if direction == 1:
            return (Df + Dbarf) / 2
        return (Dbarf - Df) / G(0, 2)
    uu = Du(u, deriv(P, P.conj()))
    PP = Du(P, deriv(Q, -gg(u)))
    QQ_ = Du(Q, deriv(R, -P))
    RR = Du(R, deriv(S, -Q))
    Pb, Qb = PP.conj(), QQ_.conj()
    W = uu * uu + 2 * PP * Pb
    # the jets are chosen with W = 1 at the point, so sqrt(W) = 1 + e W'/2
    sW = Du(1, W.g / 2)
    xx = uu / sW
    tt = xx * xx
    yy = QQ_ * Qb / W
    # z and alpha as functions of t
    t0 = tt.f
    q0, d0 = 1 + t0, (1 - t0) / 2
    zp = (2 - gg(alval) - gg(zval) * (3 - t0) / q0) / (2 * t0)
    ap = (gg(alval) / 2 - gg(zval) - q0 * zp) / d0
    zz, aa = Du(zval, zp * tt.g), Du(alval, ap * tt.g)
    q_, d_, r_ = 1 + tt, (1 - tt) / 2, 1 + yy
    m = q_ * zz
    sigma = q_ * zz + d_ * aa
    beta, eta = 2 - zz, (aa + 3 * zz - 2) / tt
    k_ = KAPPA
    a = (xx * (1 + (1 - aa / 2) * yy / r_)
         + k_ * xx * yy * q_ * ((4 * tt + 2) * yy + 3 * tt - 3) / (4 * r_**2))
    b = (3 + (1 - aa / 2 - zz) * yy / r_
         + k_ * yy * ((8 * tt**2 + 4 * tt) * yy + 11 * tt**2 + 6 * tt - 1) / (4 * r_**2))
    A = (-(aa + beta * yy) / r_**2
         - k_ * ((2 * tt**2 - tt - 1) * yy**2 - (tt**2 + 9 * tt + 6) * yy
                 + 3 - 3 * tt**2) / (2 * r_**3))
    B = (-xx * eta / r_**2 + k_ * xx * ((7 * tt + 1) * yy + 15 * tt + 9) / (2 * r_**3))
    h = sigma - m / r_ + k_ * (q_**3 / r_**2 - q_ * (q_**2 + 12 * tt) / (4 * r_))
    QPb = QQ_ * Pb
    re = (QPb * Pb + (QPb * Pb).conj()) / 2                  # Re(Q Pbar^2)
    om = (re - uu * QQ_ * Qb) / (W * sW)
    L = RR * Qb + QPb
    Z = W + QQ_ * Qb
    J = (a + A * om) * PP / sW + (b + B * om) * QPb / W + h * L / (4 * Z)
    k_of_t = 4 - aa / 2 - zz + k_ * (2 * tt**2 + tt)
    KK = -k_of_t * (uu * PP + QPb) / W
    data = dict(x=xx.f, t=t0, y=yy.f, om=om.f, L=L.f, P=P, QPb=QPb.f,
                z=gg(zval), al=gg(alval), m=m.f, sigma=sigma.f, sigmap=sigma.g,
                beta=beta.f, eta=eta.f)
    return J, KK, data


def part2(samples, seed):
    rnd = random.Random(seed)

    def rat(n=40):
        return Fr(rnd.randint(-n, n), rnd.randint(1, n))
    done = 0
    while done < samples:
        a_, b_ = rat(), rat()
        n = a_**2 + b_**2
        u = (1 - 2 * n) / (1 + 2 * n)                        # u^2 + 2|P|^2 = 1
        P = G(2 * a_ / (1 + 2 * n), 2 * b_ / (1 + 2 * n))
        Q, R, S = G(rat(), rat()), G(rat(), rat()), G(rat(), rat())
        if u == 0 or n == 0 or (Q.a == 0 and Q.b == 0):
            continue
        zval, alval = rat(), rat()
        J1, K1, D = fields_JK(u, P, Q, R, S, zval, alval, 1)
        J2, K2, _ = fields_JK(u, P, Q, R, S, zval, alval, 2)
        # vector (v1, v2) <-> v1 - i v2, so div = Re(d1 V) - Im(d2 V)
        divJ = J1.g.a - J2.g.b
        divK = K1.g.a - K2.g.b
        assert D["sigmap"].a == 0 and D["sigmap"].b == 0
        X, T_, Y, om = D["x"].a, D["t"].a, D["y"].a, D["om"].a
        zv, av = Fr(zval), Fr(alval)
        q_, d_, r_ = 1 + T_, (1 - T_) / 2, 1 + Y
        m, sigma, beta, eta = D["m"].a, D["sigma"].a, D["beta"].a, D["eta"].a
        j0 = 2 + av + (1 - 3 * T_) * zv / q_
        v = 6 * T_**2 - 2 * T_ - 1
        j = j0 + KAPPA * v
        g = 2 + 3 * zv * (1 + 5 * T_) / q_ + (2 - 4 * T_) * eta
        c = av + 3 * KAPPA * (1 - T_**2) / 2
        WW = (c + (av + g - j0 + KAPPA * ((-9 * T_**2 + 18 * T_ - 15) / 2 - v)) * Y
              + (g - j0 + KAPPA * (3 * T_**2 - T_ - 2 - 2 * v)) * Y**2)
        MM = (d_ * c + (2 * sigma - 2 * KAPPA * q_**3) * Y
              + (sigma + m + KAPPA * q_ * (T_**2 + 14 * T_ + 1) / 4) * Y**2)
        VV = (c + (2 * beta + KAPPA * (2 * T_**2 - 9 * T_ - 9)) * Y
              + (2 * beta - av + KAPPA * (7 * T_**2 + 6 * T_ + 3) / 2) * Y**2)
        TT = (X * Y * (2 * eta - KAPPA * (19 * T_ + 13))
              + X * Y**2 * (2 * eta - KAPPA * (7 * T_ + 1)))
        L = D["L"]
        cross = (L.conj() * (-VV * P + TT * D["QPb"])).a
        rhs = (j * om**2 / r_ + WW * om**2 / (Y * r_**3)
               + MM * (L.a**2 + L.b**2) / (4 * Y * r_**4)
               + om * cross / (Y * r_**4))
        assert 1 + divJ == rhs, "identity (A.28) fails"
        # 4 t^2 det H = t(1+y) + 2 x omega and Psi(p) = 4 t^2 j(t)
        assert divK == j * (T_ * r_ + 2 * X * om), "identity (A.19) fails"
        done += 1
    return done


def main():
    res = residuals()
    ok = True
    print("Part 1: exact identities in Q(x, y, z, alpha, kappa)")
    for name, val in res.items():
        good = (val == 0)
        ok &= good
        print("   %-28s = 0 : %s" % (name, good))
    n = part2(300, 20261230)
    print("Part 2: (A.28) and (A.19) hold exactly at %d random rational jets" % n)
    bad = [k for k, v in residuals(change=1).items() if v != 0]
    print("Part 3: control, coefficient 9 -> 10 in A; now nonzero:", ", ".join(bad))
    ok &= len(bad) > 0
    print("ALL CHECKS PASSED" if ok else "FAILURE")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
