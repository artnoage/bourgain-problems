"""Test E: one gap, N = 1.
(1) exact: E = z R + kappa w, so e_n = (pi n/2)(3 lambda_0 + alpha^2 + beta^2), 8 e_n = 4 pi n (lambda_0+lambda^- +lambda^+),
    = the speed of the cnoidal wave (c = -2 (lambda_0+lambda^-+lambda^+), omega = -2 pi n c) -- checked symbolically and numerically.
(2) Stokes expansion of the travelling wave from the ODE alone (no spectral theory):
    omega = k^3 - 6 I + (9/2) I^2/k^3 + ... , I = int u^2/(2k), k = 2 pi n; compared with 8 e_n from the curve.
"""
import sympy as sp
from mpmath import mp, mpf, pi
import mpmath as mpm

# (1) symbolic check of Q/R = (zR)' + kappa P/R
z, a2, b2, l0, p0 = sp.symbols('z a2 b2 l0 p0')
R2 = (z**2 - a2) * (z**2 - b2)
num1 = sp.expand(R2 + z * sp.diff(R2, z) / 2)          # (zR)' = num1/R
kap = sp.Rational(3, 2) * l0 + (a2 + b2) / 2
Qp = sp.expand(num1 + kap * (z**2 + p0))
# required: Q/R = 3 z^2 + 3/2 l0 + O(z^-2)
t = sp.symbols('t', positive=True)
Rinv = 1 / (sp.sqrt((1 - a2 * t**2) * (1 - b2 * t**2)))
ser = sp.series(sp.expand(Qp.subs(z, 1 / t) * t**4) * Rinv / t**2, t, 0, 2).removeO()
print("(1) Q/R at infinity (t = 1/z):", sp.simplify(ser - 3 / t**2 - sp.Rational(3, 2) * l0), "(should be 0)")

# (2) Stokes expansion: U'' = 3U^2 + cU + A, mean 0, period 2 pi/k; theta = k x; U = eps cos + ...
eps, k = sp.symbols('epsilon k', positive=True)
th = sp.symbols('theta')
order = 8
cs = sp.symbols('c0:%d' % (order + 1)); 
U = {1: sp.cos(th)}
c = [-k**2]
# linear operator: k^2 U'' - c U (mean part removed by A)
for m in range(2, order + 1):
    # coefficient eps^m of k^2 U'' - 3 U^2 - c U - A = 0 ;  c = sum c_j eps^j
    rhs = 0
    for i in range(1, m):
        rhs += 3 * U[i] * U[m - i]
    cm1 = sp.symbols('cm')
    for j in range(1, m - 1):
        rhs += c[j] * U[m - j]
    rhs += cm1 * U[1]
    rhs = sp.expand(sp.expand_trig(sp.expand(rhs)))
    rhs = sp.fourier_series if False else rhs
    # Fourier cos coefficients
    x = sp.symbols('x')
    rp = sp.Poly(sp.expand(rhs.subs(sp.cos(th), x)), x)
    # convert powers of cos to multiple angles through Chebyshev
    co = {}
    rem = rp
    for d in range(rp.degree(), -1, -1):
        lead = rem.coeff_monomial(x**d)
        if lead == 0: continue
        T = sp.Poly(sp.chebyshevt(d, x), x)
        f = lead / T.LC(); co[d] = sp.simplify(f); rem = rem - T * f
    solc = sp.solve(co.get(1, 0), cm1)[0]
    c.append(sp.simplify(solc))
    Um = 0
    for d, f in co.items():
        if d in (0, 1): continue
        f = sp.simplify(f.subs(cm1, solc)) if hasattr(f, 'subs') else f
        # k^2 (-d^2) u_d + k^2 u_d = f
        Um += f / (k**2 * (1 - d**2)) * sp.expand(sp.chebyshevt(d, sp.cos(th)))
    U[m] = sp.expand(Um)
cser = sum(c[j] * eps**j for j in range(len(c)))
Useries = sum(U[m] * eps**m for m in U)
u2 = sp.expand(Useries**2)
u2 = sum(u2.coeff(eps, j) * eps**j for j in range(2, order))
A2 = sp.integrate(sp.expand(u2), (th, 0, 2 * sp.pi)) / (2 * sp.pi)
Ieps = sp.expand(A2 / (2 * k))
# invert I(eps^2)
J = sp.symbols('J', positive=True)
e2 = sp.symbols('e2')
Ip = sp.Poly(sp.expand(Ieps.subs(eps, sp.sqrt(e2))), e2)
inv = 0; 
coefs = [Ip.coeff_monomial(e2**j) for j in range(0, 4)]
b1 = 1 / coefs[1]; b2_ = -coefs[2] * b1**3; b3 = (2 * coefs[2]**2 - coefs[1] * coefs[3]) * b1**5
e2s = b1 * J + b2_ * J**2 + b3 * J**3
om = sp.expand(-k * sum(c[j] * e2s**(j // 2) for j in range(0, 7, 2)))
om = sum(sp.simplify(om.coeff(J, j)) * J**j for j in range(0, 4))
print("(2) Stokes: omega(I) =", om, "+ O(I^4)")
oms = sp.lambdify((J, k), om, 'mpmath')

mp.dps = 40
from testB_curve import Curve, solve_curve
for n, I in ((1, '0.01'), (1, '0.1'), (1, '0.3'), (2, '1.5'), (3, '0.7')):
    cu, x, err = solve_curve([n], [mpf(I)])
    e = cu.band_values(cu.Q)[0]
    exact = 4 * pi * n * (3 * cu.lam0 + cu.al[0]**2 + cu.be[0]**2)
    kk = 2 * pi * n
    # cnoidal: mean value zero and period 1/n determine the three edges; independent check with elliptic integrals:
    e1, e2_, e3 = cu.lam0, cu.lam0 + cu.al[0]**2, cu.lam0 + cu.be[0]**2
    # u = lam- + lam+ - lam0 - 2 mu-type: period of the wave = 2 K(m)/sqrt(e3-e1), m=(e2-e1)/(e3-e1) complementary convention
    m1 = (e3 - e2_) / (e3 - e1)
    per = 2 * mpm.ellipk(m1) / mpm.sqrt(e3 - e1)
    # mean of u: u = e1+e2+e3 - 2 mu(x), mu in [e2,e3], mu = e3 - (e3-e2) sn^2 -> mean mu = e3 - (e3-e2)*(1-E/K)/m1
    meanmu = e3 - (e3 - e2_) * (1 - mpm.ellipe(m1) / mpm.ellipk(m1)) / m1
    mean = e1 + e2_ + e3 - 2 * meanmu
    print("   n=%d I=%s: 8 e_n=%s  4 pi n sum(lambda)=%s  diff %.1e ; 1/(n period)-1 = %.1e, mean of cnoidal wave = %.1e ; Stokes cubic polynomial - exact = %.2e (I^4/k^9 = %.1e)" % (
        n, I, mpm.nstr(8 * e, 20), mpm.nstr(exact, 20), float(8 * e - exact), float(1 / (n * per) - 1), float(mean), float(oms(mpf(I), kk) - 8 * e), float(mpf(I)**4 / kk**9)))
