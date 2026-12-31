"""Finite-gap data for the defocusing NLS (Zakharov-Shabat) on the circle of length 1.

Own program of the auditor.  Before writing it the auditor had seen the first 40 lines of the
author's hess_nls.py; nothing was taken from them.  The author compares (60.5) with difference quotients of
4 sum h_k e_k along a curve; test1_hessian.py uses second differences of H_S = -8 c_3 at prescribed actions (Newton
iteration), and test2_potential.py starts from an explicit potential and the spectrum of a Fourier matrix.
A curve is given by 2N real branch points beta_1 < ... < beta_2N, gaps G_k = [beta_(2k-1), beta_(2k)].

  w' = P/sqrt(R),    P monic of degree N,    int over every gap = 0,           w = lam + O(1/lam)
  E' = 2 Q/sqrt(R),  Q monic of degree N+1,  int over every gap = 0,           E = lam^2 + O(1/lam)
  p_h/sqrt(R):       deg p_h <= N-1,         circuit integrals -i pi h_k.

Polynomials are written in the basis  L_k = prod_(j != k)(lam - tau_j)  (tau_j = middle of the gap j), which keeps the
linear systems well conditioned.  Quadrature: Gauss-Chebyshev on the gaps; on the bands the substitution
lam = tau + (gamma/2) cosh t, which removes the square roots at the neighbouring gap also when that gap is tiny.
"""
import mpmath as mp


class Curve:
    def __init__(self, beta, M=80, ML=40):
        self.b = [mp.mpf(x) for x in beta]
        self.N = len(beta) // 2
        self.M, self.ML = M, ML
        N = self.N
        self.lo = self.b[0::2]
        self.hi = self.b[1::2]
        self.tau = [(a + c) / 2 for a, c in zip(self.lo, self.hi)]
        self.gam = [c - a for a, c in zip(self.lo, self.hi)]
        self.nodes = []
        for k in range(N):
            xs = []
            for j in range(M):
                x = self.tau[k] + self.gam[k] / 2 * mp.cos(mp.pi * (2 * j + 1) / (2 * M))
                xs.append((x, 1 / self.rest(x, k)))
            self.nodes.append(xs)
        # A[k][j] = int_(G_k) L_j / sqrt|R|
        self.A = mp.matrix(N, N)
        self.Bas = [[self.Lvec(x) for x, _ in self.nodes[k]] for k in range(N)]
        for k in range(N):
            for j in range(N):
                self.A[k, j] = mp.pi / M * mp.fsum(self.Bas[k][i][j] * self.nodes[k][i][1] for i in range(M))
        sb = mp.fsum(self.b)
        st = mp.fsum(self.tau)                     # sb = 2 st
        self.P = self.fix(lambda x: self.T(x))     # P = T + sum a_k L_k, T = prod(lam - tau_j)
        self.shift = st - sb / 2                   # Q = (lam + shift) T + ...; coefficient of lam^N equals -sum(beta)/2
        self.Q = self.fix(lambda x: (x + self.shift) * self.T(x))

    def T(self, x):
        r = mp.mpf(1)
        for t in self.tau:
            r *= x - t
        return r

    def Lvec(self, x):
        N = self.N
        pre = [mp.mpf(1)] * (N + 1)
        for j in range(N):
            pre[j + 1] = pre[j] * (x - self.tau[j])
        out = [None] * N
        suf = mp.mpf(1)
        for j in range(N - 1, -1, -1):
            out[j] = pre[j] * suf
            suf *= x - self.tau[j]
        return out

    def rest(self, x, k):
        """sqrt of the product of |x - beta| over the branch points not belonging to the gap k"""
        r = mp.mpf(1)
        for j in range(self.N):
            if j != k:
                r *= (x - self.lo[j]) * (x - self.hi[j])
        return mp.sqrt(abs(r))

    def absR(self, x):
        r = mp.mpf(1)
        for t in self.b:
            r *= x - t
        return abs(r)

    def fix(self, f):
        """coefficients a with int_(G_k) (f + sum a_j L_j)/sqrt|R| = 0 for all k"""
        N, M = self.N, self.M
        rhs = mp.matrix(N, 1)
        for k in range(N):
            rhs[k] = -mp.pi / M * mp.fsum(f(x) * r for x, r in self.nodes[k])
        return mp.lu_solve(self.A, rhs)

    def comb(self, a, x):
        L = self.Lvec(x)
        return mp.fsum(a[j] * L[j] for j in range(self.N))

    def Pv(self, x):
        return self.T(x) + self.comb(self.P, x)

    def Qv(self, x):
        return (x + self.shift) * self.T(x) + self.comb(self.Q, x)

    def sgn(self, k):
        """sqrt(R) on the upper side of the gap k (k = 0..N-1) equals i*sgn*sqrt|R|"""
        return -1 if (self.N - 1 - k) % 2 else 1

    def actions(self):
        """I_k = (i/pi) (circuit integral of w) = -(i/pi) (circuit integral of (lam-tau) w')"""
        out = []
        for k in range(self.N):
            s = mp.pi / self.M * mp.fsum((x - self.tau[k]) * self.pv(k, i, self.P, True) * r
                                         for i, (x, r) in enumerate(self.nodes[k]))
            # circuit integral of f/sqrt(R) = 2 i sgn int f/sqrt|R|;   -(i/pi)*2 i sgn*s = (2/pi) sgn s
            out.append(2 / mp.pi * self.sgn(k) * s)
        return out

    def pv(self, k, i, a, monic):
        x = self.nodes[k][i][0]
        v = mp.fsum(a[j] * self.Bas[k][i][j] for j in range(self.N))
        return v + self.T(x) if monic else v

    def third(self):
        """J_(k,3) = (1/(3 pi)) circuit integral of lam^3 Delta'/sqrt(Delta^2-4)  = -(i/(3 pi)) circuit integral of lam^3 w'"""
        out = []
        for k in range(self.N):
            s = mp.pi / self.M * mp.fsum(x ** 3 * self.pv(k, i, self.P, True) * r for i, (x, r) in enumerate(self.nodes[k]))
            out.append(2 / (3 * mp.pi) * self.sgn(k) * s)
        return out

    def ph(self, h):
        """p with circuit integrals of p/sqrt(R) equal to -i pi h_k"""
        rhs = mp.matrix(self.N, 1)
        for k in range(self.N):
            rhs[k] = -mp.pi * h[k] / 2 * self.sgn(k)
        return mp.lu_solve(self.A, rhs)

    def expansion(self, K=5):
        """coefficients of w' = P/sqrt(R) in powers of 1/lam:  1 + a1/lam + a2/lam^2 + ..."""
        # work with s = 1/lam
        def mul(a, b):
            c = [mp.mpf(0)] * (K + 1)
            for i in range(K + 1):
                for j in range(K + 1 - i):
                    c[i + j] += a[i] * b[j]
            return c
        # 1/sqrt(R) lam^N = exp( (1/2) sum_m p_m s^m/m ),  p_m = power sums of the branch points
        ex = [mp.mpf(0)] + [mp.fsum(t ** m for t in self.b) / (2 * m) for m in range(1, K + 1)]
        e = [mp.mpf(1)] + [mp.mpf(0)] * K
        for n in range(1, K + 1):
            e[n] = mp.fsum(m * ex[m] * e[n - m] for m in range(1, n + 1)) / n
        # P/lam^N
        Ts = [mp.mpf(1)] + [mp.mpf(0)] * K
        for t in self.tau:
            Ts = mul(Ts, [mp.mpf(1), -t] + [mp.mpf(0)] * (K - 1))
        tot = Ts[:]
        for k in range(self.N):
            # L_k/lam^N = s T/(lam^N (1 - tau_k s))
            geo = [self.tau[k] ** m for m in range(K + 1)]
            q = mul(Ts, geo)
            for i in range(1, K + 1):
                tot[i] += self.P[k] * q[i - 1]
        return mul(tot, e)

    def c123(self):
        a = self.expansion(5)
        # w = lam + c1/lam + c2/lam^2 + c3/lam^3:  w' = 1 - c1/lam^2 - 2 c2/lam^3 - 3 c3/lam^4
        return a[1], -a[2], -a[3] / 2, -a[4] / 3

    def mus(self):
        out = []
        for k in range(self.N):
            f = self.Pv
            a, c = self.lo[k], self.hi[k]
            fa = f(a)
            for _ in range(20):
                m = (a + c) / 2
                fm = f(m)
                if (fm > 0) == (fa > 0):
                    a, fa = m, fm
                else:
                    c = m
            x = (a + c) / 2
            for _ in range(12):
                x -= f(x) / self.dP(x)
            out.append(x)
        return out

    def dP(self, x):
        """derivative of P"""
        # T' = sum L_j;  L_k' = sum_(j != k) L_kj
        N = self.N
        L = self.Lvec(x)
        s = mp.fsum(L)
        for k in range(N):
            r = mp.mpf(0)
            for j in range(N):
                if j != k:
                    q = mp.mpf(1)
                    for l in range(N):
                        if l != k and l != j:
                            q *= x - self.tau[l]
                    r += q
            s += self.P[k] * r
        return s

    def values(self):
        """w(G_k) and E(G_k) by integration along the real axis, normalised at +infinity"""
        N = self.N
        gl = GL(self.ML)
        # right end: lam = tau + (gamma/2) cosh t on the last gap;  sqrt((lam-lo)(lam-hi)) = (gamma/2) sinh t
        k = N - 1
        w = [None] * N
        E = [None] * N
        g, t0 = self.gam[k], self.tau[k]
        # up to a far point X, then expansion in s = 1/(lam - centre) by Gauss-Legendre
        cen = (self.b[0] + self.b[-1]) / 2
        rad = (self.b[-1] - self.b[0]) / 2
        X = cen + 3 * rad + 1
        iw, iE = self.half(k, X, +1)
        fw = lambda s: (self.wp(cen + 1 / s) - 1) / s ** 2
        fE = lambda s: (self.Ep(cen + 1 / s) - 2 * (cen + 1 / s)) / s ** 2
        smax = 1 / (X - cen)
        tw = mp.fsum(smax * wt * fw(smax * y) for y, wt in gl)
        tE = mp.fsum(smax * wt * fE(smax * y) for y, wt in gl)
        w[k] = X - tw - iw
        E[k] = X ** 2 - tE - iE
        for k in range(N - 2, -1, -1):
            mid = (self.hi[k] + self.lo[k + 1]) / 2
            a1, a2 = self.half(k, mid, +1)
            b1, b2 = self.half(k + 1, mid, -1)
            w[k] = w[k + 1] - (a1 + b1)
            E[k] = E[k + 1] - (a2 + b2)
        return w, E

    def signR(self, x):
        """sqrt(R) at a real point outside the gaps"""
        n = sum(1 for t in self.lo if t > x)
        return (-1 if n % 2 else 1) * mp.sqrt(self.absR(x))

    def wp(self, x):
        return self.Pv(x) / self.signR(x)

    def Ep(self, x):
        return 2 * self.Qv(x) / self.signR(x)

    def half(self, k, X, side):
        """integrals of w' and E' over the interval between the gap k and the point X (side=+1: right of the gap)"""
        g, t0 = self.gam[k], self.tau[k]
        tmax = mp.acosh(abs(X - t0) * 2 / g)
        pieces = max(1, int(mp.ceil(tmax / 2)))
        nr = sum(1 for j in range(self.N) if self.lo[j] > max(t0, X) or (side < 0 and j == k))
        sg = -1 if nr % 2 else 1
        s1 = mp.mpf(0)
        s2 = mp.mpf(0)
        for i in range(pieces):
            a, c = tmax * i / pieces, tmax * (i + 1) / pieces
            for y, wt in GL(self.ML):
                t = a + (c - a) * y
                x = t0 + side * g / 2 * mp.cosh(t)
                r = sg / self.rest(x, k)
                s1 += (c - a) * wt * self.Pv(x) * r
                s2 += (c - a) * wt * 2 * self.Qv(x) * r
        return s1, s2

    def hess(self, h):
        """right-hand side of (60.5)"""
        ph = self.ph(h)
        s = 4 * mp.fsum(h) ** 2
        for m in self.mus():
            rho = self.Qv(m) / self.dP(m)
            s += 16 * rho * self.comb(ph, m) ** 2 / self.absR(m)
        return s

    def rho(self):
        return [self.Qv(m) / self.dP(m) for m in self.mus()]


_gl = {}


def GL(n):
    key = (n, mp.mp.prec)
    if key not in _gl:
        out = []
        for i in range(n):
            x = mp.cos(mp.pi * (i + mp.mpf(3) / 4) / (n + mp.mpf(1) / 2))
            for _ in range(100):
                p0, p1 = mp.mpf(1), x
                for j in range(2, n + 1):
                    p0, p1 = p1, ((2 * j - 1) * x * p1 - (j - 1) * p0) / j
                dp = n * (x * p1 - p0) / (x * x - 1)
                dx = p1 / dp
                x -= dx
                if abs(dx) < mp.mpf(10) ** (-mp.mp.dps + 3):
                    break
            p0, p1 = mp.mpf(1), x
            for j in range(2, n + 1):
                p0, p1 = p1, ((2 * j - 1) * x * p1 - (j - 1) * p0) / j
            dp = n * (x * p1 - p0) / (x * x - 1)
            out.append(((1 + x) / 2, 1 / ((1 - x * x) * dp * dp)))
        _gl[key] = out
    return _gl[key]
