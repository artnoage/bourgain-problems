"""Numerical control for Section 10 (not part of the proof): the nine rows of the table (0 to 8), the
value for I_1 = 300 (9) and the two values with a closed gap (10, 11).  Needs Python 3 and mpmath.
Usage: python3 check_table.py [row ...]   (default: all rows, about two minutes)

The 2N+1 edges are found from the actions by Newton's method with continuation: the actions are
increased step by step from small values, and a step is halved whenever the order of the edges is
lost, so that no start value for large actions is needed.
Left column : second derivative of t -> H(I+th) by finite differences (one-sided if a gap is closed).
Right column: the formula of Theorem 1, or (9.3) if a gap is closed."""
import sys, time
from mpmath import mp, mpf, matrix, lu_solve, sqrt, pi, cos, fsum, findroot, nstr, quad, linspace

mp.dps = 30
_nodes = {}


def cheb(M):
    if M not in _nodes:
        _nodes[M] = [cos((2 * j - 1) * pi / (2 * M)) for j in range(1, M + 1)]
    return _nodes[M]


class Curve:
    """edges e = [lambda_0, a_1, b_1, a_2, b_2, ...] of the gaps with numbers idx"""

    def __init__(self, idx, e):
        self.idx, self.e, self.N = idx, list(e), len(idx)
        N = self.N
        A = matrix(N, N)
        b = matrix(N, 1)
        for n in range(N):
            for j in range(N):
                A[n, j] = self.gap(n, lambda l, j=j: l ** j)
            b[n] = -self.gap(n, lambda l: l ** N)
        c = lu_solve(A, b)
        self.c = [c[j] for j in range(N)] + [mpf(1)]        # chi, from int_{G_n} chi/sqrt|R| = 0

    def integral(self, i, f):                               # int_{e_i}^{e_{i+1}} f/sqrt|R|
        a, b = self.e[i], self.e[i + 1]
        others = [x for j, x in enumerate(self.e) if j not in (i, i + 1)]
        q = min([min(abs(x - a), abs(x - b)) for x in others] + [b - a]) / (b - a)
        M = next(k for k in (60, 90, 135, 200, 300, 450, 700, 1000, 1500, 2200, 3300) if k * sqrt(q) > 18 or k == 3300)
        s = []
        for x in cheb(M):
            l = (a + b) / 2 + (b - a) / 2 * x
            p = mpf(1)
            for y in others:
                p *= abs(l - y)
            s.append(f(l) / sqrt(p))
        return pi / M * fsum(s)

    def gap(self, n, f):
        return self.integral(2 * n + 1, f)

    def band(self, n, f):
        return self.integral(2 * n, f)

    def chi(self, l):
        s = mpf(0)
        for c in reversed(self.c):
            s = s * l + c
        return s

    def dchi(self, l):
        return fsum(j * self.c[j] * l ** (j - 1) for j in range(1, self.N + 1))

    def absR(self, l):
        p = mpf(1)
        for x in self.e:
            p *= abs(l - x)
        return p

    def mu(self):
        out = []
        for n in range(self.N):
            a, b = self.e[2 * n + 1], self.e[2 * n + 2]
            fa = self.chi(a)
            for _ in range(110):
                m = (a + b) / 2
                if self.chi(m) * fa > 0:
                    a = m
                else:
                    b = m
            out.append((a + b) / 2)
        return out

    def actions(self):                                      # (F3): I_n = (1/pi) int l |chi|/sqrt|R| with sign
        return [self.gap(n, lambda l: l * self.chi(l)) * (-1) ** (self.N - 1 - n) / pi for n in range(self.N)]

    def expansion(self):                                    # kappa' = l^{-1/2}/2 (1 + c1/l + c2/l^2 + c3/l^3 + ...)
        N = self.N
        num = [self.c[N - j] if N >= j else mpf(0) for j in range(4)]
        p1, p2, p3 = [fsum(x ** k for x in self.e) / (2 * k) for k in (1, 2, 3)]
        ex = [mpf(1), p1, p2 + p1 ** 2 / 2, p3 + p1 * p2 + p1 ** 3 / 6]
        return [fsum(num[i] * ex[j - i] for i in range(j + 1)) for j in range(4)]

    def H(self):                                            # (2.4): e_3 = -H/16
        return 16 * self.expansion()[3] / 5

    def P(self):
        return 4 * self.expansion()[2] / 3

    def residuals(self, I):
        prev, out = 0, []
        for n in range(self.N):
            out.append(abs(self.band(n, self.chi)) / 2 - pi * (self.idx[n] - prev))
            prev = self.idx[n]
        out.append(self.expansion()[1])
        return out + [x - y for x, y in zip(self.actions(), I)]


class Lost(Exception):
    pass


def newton(idx, I, e):
    """Newton's method from the edges e; raises Lost if the order of the edges is lost"""
    k = len(e)
    for _ in range(25):
        r = Curve(idx, e).residuals(I)
        if max(abs(x) for x in r) < mpf(10) ** (-mp.dps + 6):
            return e
        J, d = matrix(k, k), mpf(10) ** (-mp.dps // 2)
        for j in range(k):
            r2 = Curve(idx, [x + (d if i == j else 0) for i, x in enumerate(e)]).residuals(I)
            for i in range(k):
                J[i, j] = (r2[i] - r[i]) / d
        dx = lu_solve(J, matrix([-x for x in r]))
        e = [x + dx[i] for i, x in enumerate(e)]
        if any(e[i] >= e[i + 1] for i in range(k - 1)):
            raise Lost
    raise Lost


def solve(idx, I):
    """continuation in the actions: t -> t^2 I, 0 < t <= 1"""
    t, dt = mpf(1) / 8, mpf(1) / 8
    e = [mpf(-1) / 100]
    for n, x in zip(idx, I):
        w = sqrt(2 * pi * n * x) * t
        e += [(pi * n) ** 2 - w, (pi * n) ** 2 + w]
    e = newton(idx, [t ** 2 * x for x in I], e)
    while t < 1:
        s = min(mpf(1), t + dt)
        try:
            e, t = newton(idx, [s ** 2 * x for x in I], e), s
        except Lost:
            dt /= 2
    return e


def theorem1(c, h):
    N, mu = c.N, c.mu()
    w = lambda n: (lambda l: abs(c.chi(l) / (l - mu[n])) / 2)
    m = [c.gap(n, w(n)) for n in range(N)]
    s2 = [c.gap(n, lambda l: (l - mu[n]) ** 2 * w(n)(l)) / m[n] for n in range(N)]
    B = matrix(N, N)
    for n in range(N):
        for k in range(N):
            B[n, k] = mpf(1) if k == n else -c.gap(n, lambda l: (l - mu[n]) ** 2 * w(n)(l) / ((l - mu[k]) * (mu[n] - mu[k]))) / m[n]
    r = lu_solve(B, matrix([3 * x for x in s2]))
    x = lu_solve(B, matrix([pi * h[n] / (4 * m[n]) for n in range(N)]))
    wmu = [abs(c.dchi(mu[k])) / (2 * sqrt(c.absR(mu[k]))) for k in range(N)]
    return -16 * fsum(r[k] * (2 * wmu[k] * x[k]) ** 2 for k in range(N)), fsum(r)


def open_gaps(idx, I, h):
    I, h = [mpf(x) for x in I], [mpf(x) for x in h]
    e, d = solve(idx, I), mpf(10) ** (-4)
    H = [Curve(idx, newton(idx, [x + s * d * y for x, y in zip(I, h)], e)).H() for s in (-2, -1, 0, 1, 2)]
    left = fsum(a * b for a, b in zip((-1, 16, -30, 16, -1), H)) / (12 * d ** 2)
    c = Curve(idx, e)
    right, sr = theorem1(c, h)
    return left, right, sr - mpf(3) / 2 * c.P()


def closed_gap(I1, J):
    """gap 1 open with action I1, gap 2 closed, direction J = (J1, J2), J2 > 0"""
    I1, J = mpf(I1), [mpf(x) for x in J]
    e1, d = solve([1], [I1]), mpf(10) ** (-4)
    c = Curve([1], e1)
    H, e = [c.H()], None
    for s in range(1, 6):
        I = [I1 + s * d * J[0], s * d * J[1]]
        if e is None:
            w, z = sqrt(4 * pi * I[1]), (2 * pi) ** 2
            e = e1 + [z - w, z + w]
        e = newton([1, 2], I, e)
        H.append(Curve([1, 2], e).H())
    co = (mpf(15) / 4, -mpf(77) / 6, mpf(107) / 6, -mpf(13), mpf(61) / 12, -mpf(5) / 6)
    left = fsum(a * b for a, b in zip(co, H)) / d ** 2
    l0, a, b = e1
    m1 = c.mu()[0]
    kappa = lambda l: pi + quad(lambda s: (b + s * s - m1) / sqrt((b + s * s - l0) * (b + s * s - a)), linspace(0, sqrt(l - b), 9))
    m2 = findroot(lambda l: kappa(l) - 2 * pi, (4 * pi ** 2, 4 * pi ** 2 + mpf(1) / 10), solver="secant")
    mass = c.gap(0, lambda l: mpf(1) / 2)
    r1 = 3 * c.gap(0, lambda l: (l - m1) ** 2 / 2) / mass
    N12 = c.gap(0, lambda l: (l - m1) ** 2 / 2 / ((l - m2) * (m1 - m2))) / mass       # = gamma_1^2 N_12
    tau1 = (b - a) / (2 * sqrt(c.absR(m1)))
    tau2 = (m2 - m1) / sqrt((m2 - a) * (m2 - b) * (m2 - l0))
    xi1 = pi * tau1 / (2 * mass) * J[0] + tau1 / tau2 * N12 * J[1]
    right = -16 * r1 / (b - a) ** 2 * xi1 ** 2 - (6 + 2 * r1 / (m2 - m1) ** 2) * J[1] ** 2
    return left, right, r1 - mpf(3) / 2 * c.P()


ROWS = [([1], ["0.01"], [1]), ([1], [5], [1]), ([1, 2], ["0.5", "0.3"], [1, "-0.7"]), ([1, 3], [8, 3], ["0.3", 1]),
        ([2, 3, 5], [6, 9, 4], [1, "-1.3", "0.4"]), ([1, 2, 3], [10, 12, 9], [1, 1, -1]),
        ([1, 2, 3, 4], [5, 4, 3, 2], [1, -1, 1, -1]), ([1, 2], [100, 80], ["-0.5", 1]),
        ([1, 2, 3], [100, 80, 60], [1, -1, 1]), ([1], [300], [1]), (5, [0, 1]), (40, ["0.5", 1])]

if __name__ == "__main__":
    for k in ([int(x) for x in sys.argv[1:]] or range(len(ROWS))):
        t0, row = time.time(), ROWS[k]
        left, right, chk = open_gaps(*row) if len(row) == 3 else closed_gap(*row)
        name = "gaps %s, I = %s, h = %s" % row if len(row) == 3 else "gap 1 open, gap 2 closed, I_1 = %s, J = %s" % row
        print("row %d: %s\n   differences %s   formula %s   sum r - (3/2)P = %s   (%.0f s)"
              % (k, name, nstr(left, 16), nstr(right, 16), nstr(chk, 3), time.time() - t0), flush=True)
