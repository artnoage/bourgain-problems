"""Independent finite-gap test of (4.6), (4.8)-(4.11), r_n <= -12 m_n.

Unknowns: the 2g+1 edges.  Conditions: band integrals of dp (gap n sits at p = n pi),
no 1/nu term in p (mean value 0), prescribed actions I_n = (2/pi) int_{G_n} v_n.
"""
import sys, random
from mpmath import mp, mpf, matrix, lu_solve, cos, sin, sqrt, pi, quad, acos, nstr

mp.dps = 45
M = 120  # Chebyshev nodes


def nodes(a, b):
    m, r = (a + b) / 2, (b - a) / 2
    return [m + r * cos((2 * k - 1) * pi / (2 * M)) for k in range(1, M + 1)]


def poly(c, x):
    s = mpf(0)
    for t in reversed(c):
        s = s * x + t
    return s


class Curve:
    def __init__(self, S, edges):
        self.S, self.g = S, len(S)
        self.e = list(edges)
        g = self.g
        e = self.e
        self.gaps = [(e[2 * j + 1], e[2 * j + 2]) for j in range(g)]
        self.bands = [(e[2 * j], e[2 * j + 1]) for j in range(g)]
        self.gn = [nodes(*G) for G in self.gaps]
        self.gw = [[self.rest(x, 2 * j + 1) for x in self.gn[j]] for j in range(g)]
        self.Q = self.normalized([mpf(1)])
        self.c = [self.zero_in_gap(j) for j in range(g)]

    def rest(self, x, i):
        """1/sqrt of |R| without the factors of the edges i, i+1"""
        p = mpf(1)
        for k, ek in enumerate(self.e):
            if k not in (i, i + 1):
                p *= abs(x - ek)
        return 1 / sqrt(p)

    def gapint(self, f, j):
        return pi / M * sum(f(x) * w for x, w in zip(self.gn[j], self.gw[j]))

    def normalized(self, top):
        """polynomial with the given top coefficients (highest first), whose g lowest
        coefficients are fixed by int_{G_n} . |R|^{-1/2} = 0"""
        g = self.g
        L = len(top)
        hi = [mpf(0)] * g + list(reversed(top))
        A = matrix(g, g)
        b = matrix(g, 1)
        for j in range(g):
            for k in range(g):
                A[j, k] = self.gapint(lambda x: x ** k, j)
            b[j] = -self.gapint(lambda x: poly(hi, x), j)
        s = lu_solve(A, b)
        return [s[k] for k in range(g)] + list(reversed(top))

    def zero_in_gap(self, j):
        a, b = self.gaps[j]
        fa = poly(self.Q, a)
        for _ in range(mp.prec + 10):
            m = (a + b) / 2
            if poly(self.Q, m) * fa > 0:
                a = m
            else:
                b = m
        return (a + b) / 2

    def bandint(self, j):
        a, b = self.bands[j]
        return pi / M * sum(abs(poly(self.Q, x)) * self.rest(x, 2 * j) for x in nodes(a, b)) / 2

    def action(self, j):
        return abs(self.gapint(lambda x: (x - self.c[j]) * poly(self.Q, x), j)) / pi

    def s(self, k):
        return sum(x ** k for x in self.e) / 2 - sum(x ** k for x in self.c)

    def conditions(self):
        out = [self.s(1)]
        prev = 0
        for j, n in enumerate(self.S):
            out.append(self.bandint(j) - pi * (n - prev))
            prev = n
        return out

    def actions(self):
        return [self.action(j) for j in range(self.g)]

    def H(self):  # -16 a_2, from p' = (1/2nu) prod(1-c/l)/sqrt(prod(1-e/l))
        A3 = self.s(3) / 3
        return 16 * A3 / 5

    def intq2(self):  # -8 a_1
        return 8 * (self.s(2) / 2) / 3

    def P(self):
        return self.normalized([mpf(6), -3 * sum(self.e)])

    def v(self, lam, j):
        """v_n(lam) = int from the left edge of |dp|"""
        a, b = self.gaps[j]
        m, r = (a + b) / 2, (b - a) / 2
        ph0 = acos((lam - m) / r)
        sg = 1 if poly(self.Q, (a + self.c[j]) / 2) > 0 else -1
        f = lambda ph: sg * poly(self.Q, m + r * cos(ph)) * self.rest(m + r * cos(ph), 2 * j + 1) / 2
        return quad(f, [ph0, (ph0 + pi) / 2, pi])

    def mn(self, j):
        w = lambda x: abs(poly(self.Q, x) / (x - self.c[j]))
        return self.gapint(lambda x: (x - self.c[j]) ** 2 * w(x), j) / self.gapint(w, j)

    def e_n(self):
        """E at the gaps: integral of P/sqrt R over the bands (sign of sqrt R = sign of Q on bands)"""
        P = self.P()
        tot, out = mpf(0), []
        for j in range(self.g):
            a, b = self.bands[j]
            tot += pi / M * sum(poly(P, x) * mp.sign(poly(self.Q, x)) * self.rest(x, 2 * j) for x in nodes(a, b))
            out.append(tot)
        return out


def solve(S, I, start, tol=mpf(10) ** (-38)):
    x = matrix(start)
    n = len(start)

    def F(x):
        C = Curve(S, [x[i] for i in range(n)])
        return matrix(C.conditions() + [a - b for a, b in zip(C.actions(), I)]), C

    f, C = F(x)
    for it in range(40):
        J = matrix(n, n)
        for k in range(n):
            d = mpf(10) ** (-20)
            y = x.copy()
            y[k] += d
            fk, _ = F(y)
            for i in range(n):
                J[i, k] = (fk[i] - f[i]) / d
        dx = lu_solve(J, -f)
        t = mpf(1)
        while True:
            y = x + t * dx
            ok = all(y[i] < y[i + 1] for i in range(n - 1))
            if ok:
                fy, Cy = F(y)
                if mp.norm(fy) < mp.norm(f) or mp.norm(fy) < tol:
                    break
            t /= 2
            if t < mpf(10) ** (-12):
                raise RuntimeError('no descent %s' % nstr(mp.norm(f), 5))
        x, f, C = y, fy, Cy
        if mp.norm(f) < tol:
            return C
    raise RuntimeError('no convergence')


def start_from_gaps(S, gam):
    """continuation start: small-gap guess, edges n^2 pi^2 -+ gamma/2"""
    e = [mpf(0)]
    for n, g in zip(S, gam):
        e += [n * n * pi ** 2 - g / 2, n * n * pi ** 2 + g / 2]
    return e


def solve_from_zero(S, I, steps=12):
    x = None
    for k in range(1, steps + 1):
        t = mpf(k) / steps
        It = [t * a for a in I]
        if x is None:
            x = start_from_gaps(S, [sqrt(8 * n * pi * a) for n, a in zip(S, It)])
            C = solve(S, It, x)
        else:
            C = solve(S, It, C.e)
    return C


def test(S, I, h):
    g = len(S)
    C = solve_from_zero(S, I)
    d = mpf(10) ** (-6)
    cs = {}
    for k in (-3, -2, -1, 1, 2, 3):
        cs[k] = solve(S, [a + k * d * b for a, b in zip(I, h)], C.e)
    cs[0] = C
    d1 = lambda f: (45 * (f(1) - f(-1)) - 9 * (f(2) - f(-2)) + (f(3) - f(-3))) / (60 * d)
    d2 = lambda f: (2 * (f(3) + f(-3)) - 27 * (f(2) + f(-2)) + 270 * (f(1) + f(-1)) - 490 * f(0)) / (180 * d * d)
    dH, ddH = d1(lambda k: cs[k].H()), d2(lambda k: cs[k].H())
    P = C.P()
    en = C.e_n()
    print('S =', S, ' I =', [nstr(a, 6) for a in I], ' h =', [nstr(a, 6) for a in h])
    print('  edges', [nstr(a, 10) for a in C.e])
    print('  H =', nstr(C.H(), 15), '  int q^2 =', nstr(C.intq2(), 15))
    print('  first derivative  : dH =', nstr(dH, 20), '   2 sum e_n h_n =', nstr(2 * sum(a * b for a, b in zip(en, h)), 20))
    den = [d1(lambda k: cs[k].e_n()[j]) for j in range(g)]
    print('  (4.10) 2 sum e_n-dot h_n =', nstr(2 * sum(a * b for a, b in zip(den, h)), 20))
    rn, mn, tot = [], [], mpf(0)
    for j in range(g):
        c = C.c[j]
        Qp = mpf(1)
        for i in range(g):
            if i != j:
                Qp *= c - C.c[i]
        r = 2 * poly(P, c) / Qp
        vd = d1(lambda k: cs[k].v(c, j))
        rn.append(r)
        mn.append(C.mn(j))
        tot += 4 * r * vd ** 2
    print('  second difference : d2H =', nstr(ddH, 20))
    print('  formula (4.6)     : 4 sum r_n vdot_n(c_n)^2 =', nstr(tot, 20))
    print('  r_n =', [nstr(a, 12) for a in rn], '  -12 m_n =', [nstr(-12 * a, 12) for a in mn],
          '  r_n<=-12m_n:', all(r <= -12 * m for r, m in zip(rn, mn)))
    # V has the expansion 12 l + b + sum r_n/(l-c_n): check at a random complex point + Im V>0
    lam = mp.mpc(random.uniform(-50, 200), random.uniform(1, 50))
    V = lambda l: 2 * poly(P, l) / poly(C.Q, l)
    b = V(mpf(10)) - 120 - sum(r / (10 - c) for r, c in zip(rn, C.c))
    print('  (4.11) residual', nstr(abs(V(lam) - 12 * lam - b - sum(r / (lam - c) for r, c in zip(rn, C.c))), 3),
          '  Im V(random upper half plane point) =', nstr(V(lam).imag, 6))
    sys.stdout.flush()
    return C


if __name__ == '__main__':
    random.seed(7)
    test([1, 2], [mpf(3) / 2, mpf(4) / 5], [mpf(1), mpf(-13) / 10])
    test([1, 3], [mpf(5), mpf(1) / 4], [mpf(-1), mpf(2)])
    test([2], [mpf(6)], [mpf(1)])
    test([1, 2, 3], [mpf(4), mpf(3), mpf(2)], [mpf(1), mpf(1), mpf(-1)])
    test([1, 2, 5], [mpf(1) / 3, mpf(7), mpf(3) / 2], [mpf(1) / 2, mpf(-1), mpf(3)])
