# Task (e) and small extra tests.  Own program, library nlslib.py.  Tests, not proofs.
import nlslib
from nlslib import *
f = lambda x, n=20: mp.nstr(mp.mpf(str(x)), n)
gmpy2.get_context().precision = BITS

print('--- E1. u = A exp(2 pi i l x): discriminant by integration of f_x = U f (Taylor), against (-1)^l 2 cos sqrt((lambda+pi l)^2-A^2)')
class PW:                                   # u given by a formula, Taylor pieces
    def __init__(self, A, l, steps=64, K=44):
        h = mpfr(1) / steps; self.h = h; self.upieces = []
        for s in range(steps):
            c = [A * gmpy2.exp(mpc(0, 1) * 2 * PI * l * s * h)]
            for k in range(1, K): c.append(c[-1] * mpc(0, 1) * 2 * PI * l / k)
            self.upieces.append(c)
    Delta = Potential.Delta
for l in (1, -2, 3):
    A = mpfr('1.7'); q = PW(A, l); er = 0
    for lam in ('-9.3', '-3.2', '0.4', '2.9', '6.1'):
        lam = mpfr(lam); z = (lam + PI * l)**2 - A * A
        ex = 2 * (-1)**(l % 2) * (gmpy2.cos(gmpy2.sqrt(z)) if z > 0 else gmpy2.cosh(gmpy2.sqrt(-z))); er = max(er, abs(q.Delta(lam) - ex))
    a, b = -PI * l - A, -PI * l + A
    I = action_from_Delta(q, -l, a, b, M=60)
    # count: exactly the gap with index -l is open; its edges satisfy Delta = 2 (-1)^l
    print('  l =', l, ' max error of Delta', f(er, 3), '  Delta at -pi l -+ A', f(q.Delta(a), 6), f(q.Delta(b), 6), '  I_{-l} - A^2 =', f(I - A * A, 3))
    c = Curve([a, b]); w, E = c.wE(); cc, _ = c.expansion()
    print('     w at the edges / pi =', f(w[0] / PI, 8), ' (expected', -l, ')   -2c1 - A^2 =', f(-2 * cc[0] - A * A, 3), '  -8c3 - ((2 pi l)^2 A^2 + A^4) =', f(-8 * cc[2] - (4 * PI * PI * l * l * A * A + A**4), 3),
          '  (60.5) for h=1:', f(c.hess([mpfr(1)])[0], 12), ' edge formula', f(c.hess_edges([mpfr(1)]), 12))

print('--- E2. H_S^* = -(8/(3 pi)) sum_n int_{G_n} |w - pi n|^3 dlambda, three gaps')
def absw_cubed(c, j, M=60, L=40):
    """int over gap j of |w-pi k|^3, |w-pi k| = |int_{e}^{lambda} P/|R|^(1/2)|, outer Gauss-Chebyshev(2nd kind) in theta, inner Gauss-Legendre in theta"""
    a, b = c.e[2 * j], c.e[2 * j + 1]; s = mpfr(0); gl = GL(L)
    def g(th):
        x = (a + b) / 2 + (b - a) / 2 * gmpy2.cos(th); r = mpfr(1)
        for q, eq in enumerate(c.e):
            if q not in (2 * j, 2 * j + 1): r *= abs(x - eq)
        return polyval(c.P, x) / gmpy2.sqrt(r)
    for i in range(1, M + 1):
        th = PI * i / (M + 1); v = th * sum(wt * g(th * y) for y, wt in gl)
        s += PI / (M + 1) * gmpy2.sin(th) * abs(v)**3
    return s * (b - a) / 2
for idx, I in (([-1, 0, 1], ['0.7', '1.3', '0.4']), ([-1, 0, 1], ['2.1', '0.35', '3.0'])):
    I = [mpfr(x) for x in I]; g = []
    N2 = sum(I)
    for k, i in zip(idx, I):
        r = gmpy2.sqrt(i); m = PI * k + (N2 / (2 * PI * k) if k else 0); g += [m - r * mpfr('0.8'), m + r * mpfr('0.8')]
    e = newton_branch(g, idx, I); c = Curve(e); H = -8 * c.expansion()[0][2]
    Hs = H - sum((2 * PI * k)**2 * i for k, i in zip(idx, I)) - 2 * N2**2
    v = -8 / (3 * PI) * sum(absw_cubed(c, j) for j in range(3))
    print('  I', [f(x, 4) for x in I], ' H_S^* =', f(Hs), '  formula', f(v), '  (sum I_n^2 =', f(sum(i * i for i in I), 8), ')')

print('--- E3. the limit of closing gaps: gaps -1,0,1, I_0 = 1.5, I_{+-1} = t -> 0; exact values from the linearization at the constant solution:')
print('    d2H/dI0dI1 = 2 + 2k/sqrt(k^2+4 I_0), k = 2 pi;  d2H/dI0^2 = 2;  4 e_1 = 2 I_0 + sqrt(k^4+4 I_0 k^2)')
I0 = mpfr('1.5'); k = 2 * PI
ex01 = 2 + 2 * k / gmpy2.sqrt(k * k + 4 * I0); exe = 2 * I0 + gmpy2.sqrt(k**4 + 4 * I0 * k * k)
nlslib.NGL = 500; MM = 1600        # small gaps: many nodes
for t in ('1e-3', '1e-5', '1e-7', '1e-9'):
    t = mpfr(t); idx = [-1, 0, 1]; I = [t, I0, t]; x1 = gmpy2.sqrt(PI**2 + I0); r = gmpy2.sqrt(t)
    e = newton_branch([-x1 - r, -x1 + r, -gmpy2.sqrt(I0), gmpy2.sqrt(I0), x1 - r, x1 + r], idx, I, M=MM); c = Curve(e, MM); w, E = c.wE()
    def B(h): return c.hess([mpfr(x) for x in h])[0]
    b01 = (B([0, 1, 1]) - B([0, 1, 0]) - B([0, 0, 1])) / 2; bm = (B([1, 0, 1]) - B([1, 0, 0]) - B([0, 0, 1])) / 2
    print('  t', f(t, 3), ' 4e_1-exact', f(4 * E[2] - exe, 4), '  H_01-exact', f(b01 - ex01, 4), '  H_00-2', f(B([0, 1, 0]) - 2, 4), '  H_11', f(B([0, 0, 1]), 12), '  H_{-1,1}', f(bm, 12))

nlslib.NGL = 90
print('--- E4. small actions: D2H_S -> 4 (sum h)^2 - 2 sum h^2')
for t in ('1e-2', '1e-4', '1e-6'):
    t = mpfr(t); idx = [-1, 0, 1]; I = [t, 2 * t, 3 * t]; g = []
    for q, i in zip(idx, I): g += [PI * q - gmpy2.sqrt(i), PI * q + gmpy2.sqrt(i)]
    e = newton_branch(g, idx, I); c = Curve(e); h = [mpfr(x) for x in ('0.3', '-1.1', '0.7')]
    print('  t', f(t, 3), '  (60.5) - limit', f(c.hess(h)[0] - 4 * sum(h)**2 + 2 * sum(x * x for x in h), 5))
