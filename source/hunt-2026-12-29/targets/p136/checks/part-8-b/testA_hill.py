"""Test A (independent of the author's script).
Direct integration of Hill's equation -y''+u y = lambda y for trigonometric potentials u with mean 0.
Checks of the normalisations used in Section 44:
   Percival:  int u^2 = 2 sum 2 pi n I_n
   (W4):      H(u) = sum (2 pi n)^3 I_n - 16 sum n int v^3 dlambda
   (44.28):   J_2(u) = sum (2 pi n)^5 I_n + 5/2 (int u^2)^2 - 640/3 pi^2 sum n^3 int v^3 + 64 sum n int v^5
with I_n = (2/pi) int v dlambda, v = arccosh((-1)^n Delta/2) on the n-th gap of the period 2 spectrum.
These potentials are not finite gap, but the gaps decrease faster than exponentially.
"""
from mpmath import mp, mpf, pi, cos, sin, sqrt, acosh, matrix, eigsy, findroot, quad
import mpmath as mpm
mp.dps = 40

def make_u(coef):
    # coef: dict k -> (a_k, b_k), u = sum a_k cos 2 pi k x + b_k sin 2 pi k x
    return coef

def taylor_u(coef, x0, order):
    """Taylor coefficients of u at x0"""
    c = [mpf(0)] * (order + 1)
    for k, (a, b) in coef.items():
        om = 2 * pi * k
        C, S = cos(om * x0), sin(om * x0)
        # derivatives of a cos(om x)+b sin(om x)
        f = mpf(1)
        for j in range(order + 1):
            r = j % 4
            if r == 0: d = a * C + b * S
            elif r == 1: d = -a * S + b * C
            elif r == 2: d = -a * C - b * S
            else: d = a * S - b * C
            c[j] += d * f
            f = f * om / (j + 1)
    return c

class Hill:
    def __init__(self, coef, steps=16, order=44):
        self.coef = coef; self.steps = steps; self.order = order
        self.h = mpf(1) / steps
        self.tay = [taylor_u(coef, i * self.h, order) for i in range(steps)]
        self.hp = [self.h ** j for j in range(order + 3)]
    def monodromy(self, lam):
        y1, d1, y2, d2 = mpf(1), mpf(0), mpf(0), mpf(1)
        for i in range(self.steps):
            t = self.tay[i]
            out = []
            for (y, d) in ((y1, d1), (y2, d2)):
                c = [mpf(0)] * (self.order + 3)
                c[0] = y; c[1] = d
                for j in range(self.order + 1):
                    s = -lam * c[j]
                    for l in range(j + 1):
                        s += t[l] * c[j - l]
                    c[j + 2] = s / ((j + 1) * (j + 2))
                yy = mpm.fsum(c[j] * self.hp[j] for j in range(self.order + 3))
                dd = mpm.fsum(j * c[j] * self.hp[j - 1] for j in range(1, self.order + 3))
                out += [yy, dd]
            y1, d1, y2, d2 = out
        return y1, d1, y2, d2
    def Delta(self, lam):
        y1, d1, y2, d2 = self.monodromy(lam)
        return y1 + d2

def eigenvalues(coef, nmax, M=36):
    """eigenvalues on period 2 functions through real Fourier matrices; e_m = exp(i pi m x)"""
    # complex Hermitian matrix; potentials here are made even (only cosines) or general
    size = 2 * M + 1
    A = mpm.matrix(size, size)
    for i in range(size):
        A[i, i] = (pi * (i - M)) ** 2
    for k, (a, b) in coef.items():
        # a cos + b sin = c e^{2 pi i k x} + cbar e^{-2 pi i k x}, c = (a - i b)/2
        c = (mpf(a) - 1j * mpf(b)) / 2
        for i in range(size):
            j = i - 2 * k     # row i, column j : coefficient u_{i-j}, i-j = 2k
            if 0 <= j < size:
                A[i, j] += c
                A[j, i] += mpm.conj(c)
    E = mpm.eighe(A, eigvals_only=True)
    E = sorted([mpm.re(e) for e in E])
    return E[: 2 * nmax + 1]

def test(coef, nmax, nq=24):
    H = Hill(coef)
    ev = eigenvalues(coef, nmax)
    lam0 = ev[0]
    I = {}; V3 = {}; V5 = {}
    for n in range(1, nmax + 1):
        lm, lp = ev[2 * n - 1], ev[2 * n]
        tau = (lm + lp) / 2; hg = (lp - lm) / 2
        if hg < mpf(10) ** (-17):
            I[n] = V3[n] = V5[n] = mpf(0); continue
        s1 = s3 = s5 = mpf(0)
        for j in range(nq):
            th = (j + mpf(1) / 2) * pi / nq
            lam = tau + hg * cos(th)
            D = H.Delta(lam) * (-1) ** n / 2
            v = acosh(D) if D > 1 else mpf(0)
            s1 += v * sin(th); s3 += v ** 3 * sin(th); s5 += v ** 5 * sin(th)
        I[n] = 2 / pi * s1 * hg * pi / nq
        V3[n] = s3 * hg * pi / nq
        V5[n] = s5 * hg * pi / nq
    # integrals of u
    N = 64
    A = Hh = J2 = mpf(0)
    for i in range(N):
        x = mpf(i) / N
        u = ux = uxx = mpf(0)
        for k, (a, b) in coef.items():
            om = 2 * pi * k
            u += a * cos(om * x) + b * sin(om * x)
            ux += om * (-a * sin(om * x) + b * cos(om * x))
            uxx += om ** 2 * (-a * cos(om * x) - b * sin(om * x))
        A += u * u; Hh += ux ** 2 / 2 + u ** 3; J2 += uxx ** 2 / 2 + 5 * u * ux ** 2 + mpf(5) / 2 * u ** 4
    A /= N; Hh /= N; J2 /= N
    P1 = 2 * mpm.fsum(2 * pi * n * I[n] for n in I)
    H4 = mpm.fsum((2 * pi * n) ** 3 * I[n] - 16 * n * V3[n] for n in I)
    J = mpm.fsum((2 * pi * n) ** 5 * I[n] for n in I) + mpf(5) / 2 * A ** 2 - mpf(640) / 3 * pi ** 2 * mpm.fsum(n ** 3 * V3[n] for n in I) + 64 * mpm.fsum(n * V5[n] for n in I)
    print("potential", {k: (float(a), float(b)) for k, (a, b) in coef.items()})
    print("  lam0 =", mpm.nstr(lam0, 15), " I_n =", [mpm.nstr(I[n], 8) for n in I])
    print("  int u^2          ", mpm.nstr(A, 20), "  2 sum 2 pi n I_n   ", mpm.nstr(P1, 20), " rel.diff", mpm.nstr((A - P1) / A, 3))
    print("  H(u)             ", mpm.nstr(Hh, 20), "  (W4)               ", mpm.nstr(H4, 20), " diff", mpm.nstr(Hh - H4, 3), "(size of 16 sum n V3:", mpm.nstr(16 * mpm.fsum(n * V3[n] for n in I), 6), ")")
    print("  J_2(u)           ", mpm.nstr(J2, 20), "  (44.28)            ", mpm.nstr(J, 20), " diff", mpm.nstr(J2 - J, 3), "(size of the V3 term:", mpm.nstr(mpf(640) / 3 * pi ** 2 * mpm.fsum(n ** 3 * V3[n] for n in I), 6), ", V5 term:", mpm.nstr(64 * mpm.fsum(n * V5[n] for n in I), 6), ")")
    return I

if __name__ == "__main__":
    test({1: (mpf(3), mpf(0))}, 6)
    test({1: (mpf(5), mpf(1)), 2: (mpf(-2), mpf(3)), 3: (mpf(1), mpf(-4))}, 11)
    # sign of u matters: u -> -u changes the cubic term
    test({1: (mpf(-5), mpf(-1)), 2: (mpf(2), mpf(-3)), 3: (mpf(-1), mpf(4))}, 11)
