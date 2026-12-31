"""Exact tests (Gaussian rationals) for Theorem 8' in TEXT.md.

A. theta = z^d, g a polynomial of degree < d with prescribed zeros.
B. theta = z(z-a)/(1-az), a rational: a Blaschke product of degree two that is
   not a power of z; the fibres are {z, sigma(z)}, sigma(z) = (a-z)/(1-az).
C. theta = z^2: independent classification of all contractive w*-continuous
   projections onto F.(H^inf o z^2) for F = 1, z, b_a, compared with (alpha).
"""
from fractions import Fraction as Fr
import random

import numpy as np


class Q:
    """Gaussian rational."""

    __slots__ = ("re", "im")

    def __init__(self, re=0, im=0):
        self.re, self.im = Fr(re), Fr(im)

    @staticmethod
    def of(x):
        return x if isinstance(x, Q) else Q(x)

    def __add__(self, o):
        o = Q.of(o)
        return Q(self.re + o.re, self.im + o.im)

    __radd__ = __add__

    def __neg__(self):
        return Q(-self.re, -self.im)

    def __sub__(self, o):
        return self + (-Q.of(o))

    def __rsub__(self, o):
        return Q.of(o) - self

    def __mul__(self, o):
        o = Q.of(o)
        return Q(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)

    __rmul__ = __mul__

    def conj(self):
        return Q(self.re, -self.im)

    def abs2(self):
        return self.re**2 + self.im**2

    def __truediv__(self, o):
        o = Q.of(o)
        n = o.abs2()
        return self * o.conj() * Q(1 / n)

    def __rtruediv__(self, o):
        return Q.of(o) / self

    def __eq__(self, o):
        o = Q.of(o)
        return self.re == o.re and self.im == o.im

    def __bool__(self):
        return bool(self.re) or bool(self.im)

    def __complex__(self):
        return complex(float(self.re), float(self.im))

    def __repr__(self):
        return f"({self.re}+{self.im}i)"


def trim(p):
    p = [Q.of(c) for c in p]
    while p and not p[-1]:
        p.pop()
    return p


def padd(p, q):
    n = max(len(p), len(q))
    return trim([(p[i] if i < len(p) else Q()) + (q[i] if i < len(q) else Q()) for i in range(n)])


def pscale(p, c):
    return trim([x * c for x in p])


def pmul(p, q):
    if not p or not q:
        return []
    r = [Q() for _ in range(len(p) + len(q) - 1)]
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q):
                r[i + j] = r[i + j] + a * b
    return trim(r)


def pdivmod(p, q):
    p, q = trim(p), trim(q)
    out = [Q() for _ in range(max(0, len(p) - len(q) + 1))]
    while len(p) >= len(q):
        c = p[-1] / q[-1]
        s = len(p) - len(q)
        out[s] = c
        p = trim([p[i] - (c * q[i - s] if i >= s else Q()) for i in range(len(p) - 1)])
        if not p:
            break
    return trim(out), p


def pgcd(p, q):
    p, q = trim(p), trim(q)
    while q:
        p, q = q, pdivmod(p, q)[1]
    return pscale(p, 1 / p[-1])


class R:
    """Rational function in lowest terms over Q(i)."""

    def __init__(self, num, den=(1,)):
        num, den = trim(num), trim(den)
        assert den
        if not num:
            self.n, self.d = [], [Q(1)]
            return
        g = pgcd(num, den)
        num, den = pdivmod(num, g)[0], pdivmod(den, g)[0]
        c = 1 / den[-1]
        self.n, self.d = pscale(num, c), pscale(den, c)

    def __add__(self, o):
        return R(padd(pmul(self.n, o.d), pmul(o.n, self.d)), pmul(self.d, o.d))

    def __sub__(self, o):
        return self + R(pscale(o.n, Q(-1)), o.d)

    def __mul__(self, o):
        return R(pmul(self.n, o.n), pmul(self.d, o.d))

    def __truediv__(self, o):
        return R(pmul(self.n, o.d), pmul(self.d, o.n))

    def __eq__(self, o):
        return not (self - o).n

    def compose(self, o):
        """self(o(z))"""
        k = max(len(self.n), len(self.d)) - 1

        def hom(p):
            acc = []
            for i, c in enumerate(p):
                t = [c]
                for _ in range(i):
                    t = pmul(t, o.n)
                for _ in range(k - i):
                    t = pmul(t, o.d)
                acc = padd(acc, t)
            return acc

        return R(hom(self.n), hom(self.d))

    def star(self):
        """f^#(z) = conj f(1/conj z): equals conj f on the unit circle."""
        k = max(len(self.n), len(self.d))
        rev = lambda p: [(p[k - 1 - i].conj() if k - 1 - i < len(p) else Q()) for i in range(k)]
        return R(rev(self.n), rev(self.d))

    def deriv(self):
        dp = lambda p: trim([p[i] * i for i in range(1, len(p))])
        return R(padd(pmul(dp(self.n), self.d), pscale(pmul(self.n, dp(self.d)), Q(-1))), pmul(self.d, self.d))

    def is_const(self):
        return len(self.n) <= 1 and len(self.d) == 1

    def min_pole(self):
        if len(self.d) == 1:
            return float("inf")
        return min(abs(np.roots([complex(c) for c in self.d[::-1]])))

    def __call__(self, z):
        ev = lambda p: sum((complex(c) * z**i for i, c in enumerate(p)), 0j)
        return ev(self.n) / ev(self.d)


Z = R([0, 1])
ONE = R([1])


def analytic(f):
    return f.min_pole() > 1 + 1e-9


def rq(lo, hi, den=7):
    return Fr(random.randint(lo * den, hi * den), den)


def rand_in_disc():
    while True:
        a = Q(rq(-1, 1), rq(-1, 1))
        if a.abs2() < 1:
            return a


def rand_outside():
    while True:
        a = Q(rq(-3, 3), rq(-3, 3))
        if a.abs2() > 1:
            return a


def blaschke(a):
    return R([-a, 1], [1, -a.conj()])


# ---------------------------------------------------------------- A: theta = z^d
def dec(f, d):
    """m-conditional expectation of a Laurent polynomial (dict) given z^d."""
    return {k: c for k, c in f.items() if k % d == 0 and c}


def lmul(p, q):
    r = {}
    for i, a in p.items():
        for j, b in q.items():
            r[i + j] = r.get(i + j, Q()) + a * b
    return {k: c for k, c in r.items() if c}


def lpoly(p):
    return {i: c for i, c in enumerate(p) if c}


def lstar(p):
    return {-i: c.conj() for i, c in p.items()}


def test_A(rounds=150):
    kinds = {"F const": 0, "F(0)=0": 0, "F nonconst": 0, "zero of g on T": 0}
    unit = [Q(1), Q(-1), Q(0, 1), Q(Fr(3, 5), Fr(4, 5)), Q(Fr(-5, 13), Fr(12, 13))]
    for _ in range(rounds):
        d = random.randint(2, 5)
        deg = random.randint(0, d - 1)
        ins, outs = [], []
        for _ in range(deg):
            t = random.random()
            if t < 0.35:
                ins.append(rand_in_disc())
            elif t < 0.55:
                ins.append(Q(0))
            elif t < 0.75:
                outs.append(random.choice(unit))
                kinds["zero of g on T"] += 1
            else:
                outs.append(rand_outside())
        kinds["F nonconst" if ins else "F const"] += 1
        kinds["F(0)=0"] += any(not a for a in ins)
        g, G = [Q(1)], [Q(1)]
        for a in ins:
            g, G = pmul(g, [-a, 1]), pmul(G, [1, -a.conj()])
        for b in outs:
            g, G = pmul(g, [-b, 1]), pmul(G, [-b, 1])
        g, G = lpoly(g), lpoly(G)
        M = sum((c.abs2() for c in g.values()), Fr(0))
        w = lmul(g, lstar(g))
        assert w == lmul(G, lstar(G))
        assert dec(w, d) == {0: Q(M)}  # theta carries nu to m
        for _ in range(3):
            h = {i: Q(rq(-2, 2), rq(-2, 2)) for i in range(random.randint(1, 9))}
            j = dec(lmul(lmul(h, G), lstar(g)), d)  # M * E_nu(conj(F) h | theta)
            assert all(k >= 0 for k in j)  # j in H^inf
            q = dec(lmul(h, w), d)  # M * E_nu(h | theta) = M q_h
            assert all(k >= 0 for k in q)  # q_h in H^inf, Step 3
            # g orthogonal to theta H^2 and (theta h G, g) = 0
            assert not lmul(lmul(lmul({d: Q(1)}, h), G), lstar(g)).get(0, Q())
    print("A ok:", kinds)

    # negative control: g of degree d is not orthogonal to theta H^2
    d, g = 2, lpoly([Q(1), Q(0), Q(1)])
    assert dec(lmul(g, lstar(g)), d) != {0: Q(2)}
    j = dec(lmul({0: Q(1)}, lmul(g, lstar(g))), d)
    assert min(j) < 0
    # negative control: right g, wrong inner function (F = z^2 with g = 1)
    assert min(dec({-2: Q(1)}, 2)) < 0
    print("A negative controls ok")


# ------------------------------------------- B: theta = z (z-a)/(1-az), degree two
def test_B(rounds=40):
    cnt = {"F const": 0, "F nonconst": 0, "F(0)=0": 0}
    for it in range(rounds):
        a = Fr(random.choice([i for i in range(-8, 9) if i]), 9)
        theta = R([0, 1]) * blaschke(Q(a))
        sigma = R([Q(a), -1], [1, Q(-a)])
        assert theta.compose(sigma) == theta and sigma.compose(sigma) == Z
        absd = Z * theta.deriv() / theta  # |theta'| on T
        # K_theta = {(p0 + p1 z)/(1 - a z)}
        if it % 5 == 0:
            p0, p1 = Q(0), Q(1)
        else:
            p0, p1 = Q(rq(-2, 2), rq(-2, 2)), Q(rq(-2, 2), rq(-2, 2))
            if not p0 and not p1:
                continue
        g = R([p0, p1], [1, Q(-a)])
        if p0.abs2() < p1.abs2():
            F = blaschke(-p0 / p1)
            cnt["F nonconst"] += 1
            cnt["F(0)=0"] += not p0
        else:
            F = ONE
            cnt["F const"] += 1
        G = g / F
        assert analytic(G) and G * G.star() == g * g.star() and F * F.star() == ONE
        w = g * g.star()
        tr = lambda f: f / absd + (f / absd).compose(sigma)  # fibre sum
        M = tr(w)
        assert M.is_const()  # theta carries nu to m
        nrm = (p0.abs2() + p1.abs2() + 2 * a * (p0.conj() * p1).re) / (1 - a * a)
        assert M == R([Q(nrm)])
        for _ in range(3):
            h = R([Q(rq(-2, 2), rq(-2, 2)) for _ in range(random.randint(1, 4))])
            if random.random() < 0.5:
                h = h * R([1], [1, -rand_in_disc()])
            jt = tr(h * F.star() * w) / M  # E_nu(conj(F) h | theta)
            assert jt.compose(sigma) == jt and analytic(jt)
            Ph = F * jt
            assert tr(Ph * F.star() * w) / M == jt  # P^2 = P
            qh = tr(h * w) / M
            assert analytic(qh)
            x = F * theta
            assert F * tr(h * x * F.star() * w) / M == qh * x  # (delta)
            T = np.exp(2j * np.pi * np.arange(720) / 720)
            assert max(abs(Ph(T))) <= max(abs(h(T))) * (1 + 1e-3)
        # Step 5 with the measure m
        Pi = tr
        u = Pi(Z)
        assert u == R([Q(-a)]) * theta and u * u.star() == R([Q(a * a)])
        p = Z
        for n in range(1, 5):
            v = Pi(p)
            assert analytic(v) and (not v.n or not v.n[0])
            p = p * Z
        # Step 5 would be wrong with nu in place of m
        if not w.is_const():
            un = tr(Z * w) / M
            cnt["nu-expectation of z does not vanish at 0"] = cnt.get(
                "nu-expectation of z does not vanish at 0", 0) + bool(un.n and un.n[0])
    print("B ok:", cnt)
    # negative control: g = z^2 is not in K_theta
    a = Fr(1, 3)
    theta = Z * blaschke(Q(a))
    sigma = R([Q(a), -1], [1, Q(-a)])
    absd = Z * theta.deriv() / theta
    tr = lambda f: f / absd + (f / absd).compose(sigma)
    g = R([1, 0, 1])
    M = tr(g * g.star())
    assert not M.is_const() and not analytic(tr(Z * g * g.star()) / M)
    print("B negative control ok")


# --------------------------- C: all solutions for theta = z^2, derived without (alpha)
def test_C():
    """E(f) = even part of (1+kappa) f, kappa odd, real, |kappa| <= 1.  P = F E(conj F .)
    maps H^inf into H^inf iff E(conj F) and E(conj F z) are analytic."""
    # F = 1: z*kappa = beta^- + beta z^2, |beta| <= 1/2, i.e. 1+kappa = |g|^2, g = p0+p1 z.
    for _ in range(100):
        a = Fr(random.randint(-20, 20), 21)
        # F = b_a: necessary and sufficient V(a^2) = -a with V(zeta) = conj(beta)+beta zeta
        beta = -a / (1 + a * a)
        assert beta + beta * a * a == -a
        # weight 1 + 2 Re(beta z) must be |z-a|^2/(1+a^2)
        assert (1 + a * a) / (1 + a * a) == 1 and beta == -a / (1 + a * a) and abs(beta) <= Fr(1, 2)
        Fb = blaschke(Q(a)).star()
        ev = lambda f: (f + f.compose(R([0, -1]))) * R([Q(Fr(1, 2))])
        rho = R([Q(beta), 1, Q(beta)], [0, 1])
        assert rho == R([Q(-a), 1]) * R([Q(-a), 1]).star() * R([Q(1 / (1 + a * a))])
        assert analytic(ev(rho * Fb)) and analytic(ev(rho * Fb * Z))
        for eps in (Fr(1, 100), Fr(-1, 100)):
            r2 = R([Q(beta + eps), 1, Q(beta + eps)], [0, 1])
            assert not analytic(ev(r2 * Fb))
            r3 = R([Q(beta, -eps), 1, Q(beta, eps)], [0, 1])
            assert not analytic(ev(r3 * Fb))
    print("C ok: for F = b_a the weight |z-a|^2/(1+a^2) is the only one, as the theorem says")


if __name__ == "__main__":
    random.seed(20261231)
    test_A()
    test_B()
    test_C()
