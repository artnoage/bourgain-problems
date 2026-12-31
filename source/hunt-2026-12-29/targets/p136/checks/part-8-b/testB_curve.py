"""Test B: Lemma 44.1 on spectral curves with N = 1, 2, 3 gaps, high precision.
Everything is computed from the definitions in the proof of Lemma 44.1 (polynomials P, Q, root R),
not from the integral equations of 44.4.
  w'(z) = P(z^2)/R(z),  P monic of degree N,  int_{g_n} w' = 0,  w = pi n on g_n
  E'(z) = Q(z^2)/R(z),  Q = 3 x^{N+1}+...,     int_{g_n} E' = 0,  E' = 3 z^2 + (3/2) lambda_0 + O(z^-2)
H* = -16 sum n int v^3 dlambda.   Claim: dH*/dI_n = 8 (e_n - (pi n)^3).
"""
from mpmath import mp, mpf, pi, cos, sin, sqrt, matrix, lu_solve
import mpmath as mpm
import sys
mp.dps = 50

class Curve:
    def __init__(self, E, c, d, nq=40):
        self.E = list(E); self.N = len(E); self.c = list(c); self.d = list(d); self.nq = nq
        N = self.N
        self.al = [c[k] - d[k] for k in range(N)]; self.be = [c[k] + d[k] for k in range(N)]
        self.th = [(j + mpf(1) / 2) * pi / nq for j in range(nq)]
        self.sq = mpm.fsum(self.al[k] ** 2 + self.be[k] ** 2 for k in range(N)) / 2
        self.solve_forms()
    def Rred(self, n, s):
        """R(s+i0)/(i rho_n(s)) on the n-th gap"""
        r = sqrt((s + self.c[n]) ** 2 - self.d[n] ** 2)
        for k in range(self.N):
            if k == n: continue
            f = sqrt((s ** 2 - self.al[k] ** 2) * (s ** 2 - self.be[k] ** 2))
            r *= f if s > self.c[k] else -f
        return r
    def solve_forms(self):
        N = self.N
        A = matrix(N, N); bP = matrix(N, 1); bQ = matrix(N, 1)
        self.nodes = []
        for n in range(N):
            row = [mpf(0)] * (N + 2)
            nd = []
            for t in self.th:
                s = self.c[n] + self.d[n] * cos(t); rr = self.Rred(n, s)
                nd.append((s, rr))
                x = s * s; p = 1 / rr
                for m in range(N + 2):
                    row[m] += p; p *= x
            self.nodes.append(nd)
            for m in range(N): A[n, m] = row[m]
            bP[n] = -row[N]
            self_row = row
            bQ[n] = -3 * row[N + 1]
            if n == 0: self.rows = []
            self.rows.append(row)
        p = lu_solve(A, bP)
        self.P = [p[m] for m in range(N)] + [mpf(1)]
        self.lam0 = -2 * (self.P[N - 1] + self.sq)
        qN = mpf(3) / 2 * self.lam0 - 3 * self.sq
        for n in range(N): bQ[n] -= qN * self.rows[n][N]
        q = lu_solve(A, bQ)
        self.Q = [q[m] for m in range(N)] + [qN, mpf(3)]
    def poly(self, c, x):
        r = mpf(0)
        for a in reversed(c): r = r * x + a
        return r
    def v_coef(self, n):
        """v(theta) = sum_m f_m/m sin(m theta) on g_n, s = c_n + d_n cos(theta)"""
        nq = self.nq
        f = [self.poly(self.P, s * s) / rr for (s, rr) in self.nodes[n]]
        M = nq // 2
        fm = [2 * mpm.fsum(f[j] * cos(m * self.th[j]) for j in range(nq)) / nq for m in range(1, M)]
        return fm
    def v_vals(self, n):
        fm = self.v_coef(n)
        return [mpm.fsum(fm[m - 1] / m * sin(m * t) for m in range(1, len(fm) + 1)) for t in self.th]
    def action(self, n):
        v = self.v_vals(n)
        return 4 / pi * mpm.fsum(v[j] * self.nodes[n][j][0] * self.d[n] * sin(self.th[j]) for j in range(self.nq)) * pi / self.nq
    def Hstar(self):
        s = mpf(0)
        for n in range(self.N):
            v = self.v_vals(n)
            s += self.E[n] * mpm.fsum(v[j] ** 3 * 2 * self.nodes[n][j][0] * self.d[n] * sin(self.th[j]) for j in range(self.nq)) * pi / self.nq
        return -16 * s
    def band_int(self, c, lo, hi, nq=60):
        """int_lo^hi poly(z^2)/R(z) dz over a band; both ends are branch points (or lo = 0)"""
        if lo == 0:
            # x = hi cos t, t in [0, pi/2]; even integrand -> half of the periodic trapezoid
            mid, h = mpf(0), hi
        else:
            mid, h = (lo + hi) / 2, (hi - lo) / 2
        s = mpf(0)
        for j in range(nq):
            t = (j + mpf(1) / 2) * pi / nq
            x = mid + h * cos(t)
            r = mpf(1)
            for k in range(self.N):
                f = sqrt((x ** 2 - self.al[k] ** 2) * (x ** 2 - self.be[k] ** 2))
                r *= f if x > self.c[k] else -f
            s += self.poly(c, x * x) / r * h * sin(t)
        s *= pi / nq
        return s / 2 if lo == 0 else s
    def band_values(self, c):
        """values on the gaps of the odd primitive"""
        out = []; tot = mpf(0); lo = mpf(0)
        for k in range(self.N):
            tot += self.band_int(c, lo, self.al[k]); out.append(tot); lo = self.be[k]
        return out

def solve_curve(E, I, start=None):
    """Newton for (c, d) such that w = pi n on g_n and I_n given"""
    N = len(E)
    if start is None:
        c = [pi * n for n in E]; d = [sqrt(I[k] / (2 * pi * E[k])) for k in range(N)]
        x = c + d
    else: x = list(start)
    def F(x):
        cu = Curve(E, x[:N], x[N:])
        wv = cu.band_values(cu.P)
        return [wv[k] - pi * E[k] for k in range(N)] + [cu.action(k) - I[k] for k in range(N)]
    for it in range(30):
        f0 = F(x)
        err = max(abs(t) for t in f0)
        if err < mpf(10) ** (-(mp.dps - 12)): break
        J = matrix(2 * N, 2 * N); h = mpf(10) ** (-20)
        for i in range(2 * N):
            y = list(x); y[i] += h
            fi = F(y)
            for k in range(2 * N): J[k, i] = (fi[k] - f0[k]) / h
        dx = lu_solve(J, matrix([-t for t in f0]))
        x = [x[i] + dx[i] for i in range(2 * N)]
    return Curve(E, x[:N], x[N:]), x, err

def test(E, I):
    I = [mpf(t) for t in I]
    cu, x, err = solve_curve(E, I)
    ev = cu.band_values(cu.Q)
    r = [ev[k] - (pi * E[k]) ** 3 for k in range(len(E))]
    print("E =", E, " I =", [mpm.nstr(t, 6) for t in I], " residual", mpm.nstr(err, 2), " lambda_0 =", mpm.nstr(cu.lam0, 15))
    h = mpf(10) ** (-12)
    for n in range(len(E)):
        Ip = list(I); Ip[n] += h; Im = list(I); Im[n] -= h
        cp, _, _ = solve_curve(E, Ip, x); cm, _, _ = solve_curve(E, Im, x)
        num = (cp.Hstar() - cm.Hstar()) / (2 * h)
        print("   n = %d: dH*/dI_n (differences) = %s   8 r_n = %s   diff = %s ;  dV3/dI_n = 8(r_n+3/4 I_n) = %s" % (
            E[n], mpm.nstr(num, 22), mpm.nstr(8 * r[n], 22), mpm.nstr(num - 8 * r[n], 3), mpm.nstr(8 * (r[n] + mpf(3) / 4 * I[n]), 10)))
    return cu, r

if __name__ == "__main__":
    test([1], ['0.3'])
    test([2], ['1.5'])
    test([1, 2], ['0.3', '0.2'])
    test([1, 3], ['0.8', '0.5'])
    test([1, 2, 3], ['0.4', '0.3', '0.6'])
    test([2, 3, 7], ['1.0', '0.7', '2.0'])
