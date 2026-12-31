"""Numerical test (not part of the proof) of
     d^2 H(I)[h,h] = -16 sum_k r_k (d_h y_k)^2
for finite gap potentials.  High precision Gauss-Chebyshev quadrature + Newton."""
import sys
from mpmath import mp, mpf, matrix, lu_solve, sqrt, pi, cos, acosh, fsum

mp.dps = 30
M = 44


def nodes(a, b):
    c, d = (a + b) / 2, (b - a) / 2
    return [c + d * cos((2 * j - 1) * pi / (2 * M)) for j in range(1, M + 1)]


class Curve:
    def __init__(self, idx, e):
        # e = [l0, a1, b1, a2, b2, ...]
        self.idx, self.e = idx, list(e)
        self.N = len(idx)
        N = self.N
        # chi = l^N + sum_{j<N} c_j l^j, int_{gap} chi/sqrt|R| = 0
        A = matrix(N, N)
        rhs = matrix(N, 1)
        for n in range(N):
            for j in range(N):
                A[n, j] = self.gapint(n, lambda l, j=j: l ** j)
            rhs[n] = -self.gapint(n, lambda l: l ** N)
        c = lu_solve(A, rhs)
        self.c = [c[j] for j in range(N)] + [mpf(1)]

    def gap(self, n):
        return self.e[1 + 2 * n], self.e[2 + 2 * n]

    def rest(self, l, skip):
        p = mpf(1)
        for j, ej in enumerate(self.e):
            if j not in skip:
                p *= abs(l - ej)
        return sqrt(p)

    def gapint(self, n, f):
        """int over gap n of f / sqrt|R|"""
        a, b = self.gap(n)
        return pi / M * fsum(f(l) / self.rest(l, (1 + 2 * n, 2 + 2 * n)) for l in nodes(a, b))

    def bandint(self, n, f):
        """int over the band from e[2n] to e[2n+1] of f / sqrt|R|"""
        a, b = self.e[2 * n], self.e[2 * n + 1]
        return pi / M * fsum(f(l) / self.rest(l, (2 * n, 2 * n + 1)) for l in nodes(a, b))

    def chi(self, l):
        s = mpf(0)
        for c in reversed(self.c):
            s = s * l + c
        return s

    def dchi(self, l):
        s = mpf(0)
        for j in range(self.N, 0, -1):
            s = s * l + j * self.c[j]
        return s

    def R(self, l):
        p = mpf(1)
        for ej in self.e:
            p *= (l - ej)
        return p

    def mu(self):
        out = []
        for n in range(self.N):
            a, b = self.gap(n)
            fa = self.chi(a)
            for _ in range(200):
                m = (a + b) / 2
                fm = self.chi(m)
                if fm * fa > 0:
                    a = m
                else:
                    b = m
            out.append((a + b) / 2)
        return out

    def action(self, n):
        # I_n = (2/pi) int y = -(2/pi) int l y' dl , y' = -(l-mu) w , |y'| = |chi|/(2 sqrt|R|)
        mu = self.mu()[n]
        s = self.gapint(n, lambda l: l * (l - mu) * abs(self.chi(l) / (l - mu)))
        return 2 / pi * s / 2

    def expansion(self):
        """coefficients c1,c2,c3 of kappa' = (1/(2 sqrt l)) (1 + c1/l + c2/l^2 + c3/l^3 + ..)"""
        N = self.N
        # numerator series in 1/l
        num = [self.c[N - j] if N - j >= 0 else mpf(0) for j in range(4)]
        # 1/sqrt(prod(1-e/l)) = exp(1/2 sum_k p_k/(k l^k))
        p = [None] + [fsum(ej ** k for ej in self.e) for k in range(1, 4)]
        s1, s2, s3 = p[1] / 2, p[2] / 4, p[3] / 6
        ex = [mpf(1), s1, s2 + s1 ** 2 / 2, s3 + s1 * s2 + s1 ** 3 / 6]
        return [fsum(num[i] * ex[j - i] for i in range(j + 1)) for j in range(4)]

    def residuals(self, I):
        out = []
        prev = 0
        for n in range(self.N):
            v = abs(self.bandint(n, self.chi)) / 2
            out.append(v - pi * (self.idx[n] - prev))
            prev = self.idx[n]
        out.append(self.expansion()[1])
        for n in range(self.N):
            out.append(self.action(n) - I[n])
        return out

    def H(self):
        return 16 * self.expansion()[3] / 5

    def P(self):
        return 4 * self.expansion()[2] / 3


def solve(idx, I, start=None):
    N = len(idx)
    if start is None:
        e = [mpf(0)]
        for n, In in zip(idx, I):
            d = sqrt(2 * pi * n * In)
            e += [(pi * n) ** 2 - d, (pi * n) ** 2 + d]
        e[0] = -mpf(1) / 100
    else:
        e = list(start)
    for it in range(40):
        c = Curve(idx, e)
        r = c.residuals(I)
        nr = max(abs(x) for x in r)
        if nr < mpf(10) ** (-mp.dps + 6):
            return c
        J = matrix(2 * N + 1, 2 * N + 1)
        h = mpf(10) ** (-mp.dps // 2)
        for j in range(2 * N + 1):
            e2 = list(e)
            e2[j] += h
            r2 = Curve(idx, e2).residuals(I)
            for i in range(2 * N + 1):
                J[i, j] = (r2[i] - r[i]) / h
        dx = lu_solve(J, matrix([-x for x in r]))
        t = mpf(1)
        for _h in range(400):
            enew = [e[j] + t * dx[j] for j in range(2 * N + 1)]
            if all(enew[j] < enew[j + 1] for j in range(2 * N)):
                break
            t /= 2
        else:
            raise SystemExit("no admissible step after 400 halvings, iteration %d, start ordered: %s, start %s" % (it, all(e[j]<e[j+1] for j in range(2*N)), [mp.nstr(x,6) for x in e]))
        e = enew
    raise RuntimeError("no convergence, residual %s" % nr)


def analytic_hessian(c, h):
    """-16 sum r_k (d_h y_k)^2, computed from the curve alone"""
    N = c.N
    mu = c.mu()
    w = lambda n: (lambda l: abs(c.chi(l) / (l - mu[n])) / 2)
    m = [c.gapint(n, w(n)) for n in range(N)]
    sig2 = [c.gapint(n, lambda l: (l - mu[n]) ** 2 * w(n)(l)) / m[n] for n in range(N)]
    A = matrix(N, N)
    for n in range(N):
        for k in range(N):
            if k != n:
                A[n, k] = c.gapint(n, lambda l: (l - mu[n]) ** 2 * w(n)(l) / ((l - mu[k]) * (mu[n] - mu[k]))) / m[n]
    one = matrix(N, N)
    for n in range(N):
        one[n, n] = 1
    r = lu_solve(one - A, matrix([3 * s for s in sig2]))
    # h_n = (4/pi) m_n ((1-A)x)_n ,  x_k = ydot_k/(2 w_k(mu_k)), w_k(l)=|kappa'|/|l-mu_k|
    x = lu_solve(one - A, matrix([pi * h[n] / (4 * m[n]) for n in range(N)]))
    wk = [abs(c.dchi(mu[k])) / (2 * sqrt(abs(c.R(mu[k])))) for k in range(N)]
    yd = [2 * wk[k] * x[k] for k in range(N)]
    Q = -16 * fsum(r[k] * yd[k] ** 2 for k in range(N))
    return Q, [r[k] for k in range(N)], sig2, A


def test(idx, I, h):
    I = [mpf(x) for x in I]
    h = [mpf(x) for x in h]
    c0 = solve(idx, I)
    eps = mpf(10) ** (-6)
    vals = []
    for s in (-2, -1, 0, 1, 2):
        c = solve(idx, [I[j] + s * eps * h[j] for j in range(len(I))], start=c0.e)
        vals.append(c.H())
    num = (-vals[0] + 16 * vals[1] - 30 * vals[2] + 16 * vals[3] - vals[4]) / (12 * eps ** 2)
    Q, r, sig2, A = analytic_hessian(c0, h)
    P = c0.P()
    print("idx", idx, "I", [mp.nstr(x, 5) for x in I], "h", [mp.nstr(x, 5) for x in h])
    print("  edges", [mp.nstr(x, 10) for x in c0.e])
    print("  P - sum 2 pi n I_n =", mp.nstr(P - fsum(2 * pi * n * x for n, x in zip(idx, I)), 5))
    print("  r_k", [mp.nstr(x, 8) for x in r], " 3 sigma_k^2", [mp.nstr(3 * x, 8) for x in sig2])
    print("  numeric d2H =", mp.nstr(num, 16))
    print("  formula     =", mp.nstr(Q, 16), "   -6|h|^2 =", mp.nstr(-6 * fsum(x * x for x in h), 8))
    sys.stdout.flush()


if __name__ == "__main__":
    k = int(sys.argv[1])
    T = [([1, 2], ["20", "15"], [1, "-1"]),
         ([1, 3], ["8", "3"], ["0.3", 1]),
         ([2, 3, 5], ["6", "9", "4"], [1, "-1.3", "0.4"]),
         ([1, 2], ["60", "0.05"], ["0.2", 1]),
         ([1, 2, 3], ["10", "12", "9"], [1, 1, "-1"]),
         ([1, 2], ["100", "80"], ["-0.5", 1])]
    test(*T[k])
