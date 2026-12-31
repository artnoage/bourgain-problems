"""
The stationary front between two poles, exactly (used in AUDIT-PLANE-UNIFORM-MODULI-1.md, Section 4 and 5).
Stationary solutions of  d_n Lam = Lam + Lam Lam''/2 - Lam'^2 :  Lam'^2 = (4/3) Lam (1-(Lam/Lam_m)^3).  With the arc length th from the middle:
   a = -(2/sqrt3) tanh(sqrt3 th),  e = (4/3) sech^2(sqrt3 th),  p = 2e,  gamma = 0,  V = 2 sech^2(sqrt3 th),
   alpha = alpha_m sech^{4/3}(sqrt3 th),  alpha_m = B(1/6,1/2)/B(5/6,1/2),   dy ~ sech^{1/3}(sqrt3 th) dth.
Part 1: computer algebra check of (1.2), (2.2), (2.3), (2.9) on this solution.
Part 2: averages with respect to dy: <alpha>=1, <e>=1/3, <V>=1/2  (quadrature).
Part 3: long time limits of the ratios of Proposition 4 (psi=1): 3, and of Theorem 7(b): sup g/h, (-L+2 delta V-lam)g = alpha h, (-L+delta V)h = lam h.
"""
import numpy as np, sympy as sp
from scipy.special import beta
from scipy.linalg import eigh_tridiagonal, solve_banded
from scipy.integrate import quad

th = sp.symbols('theta', real=True); r3 = sp.sqrt(3)
D = lambda f: sp.diff(f, th)
a = -2/r3*sp.tanh(r3*th); e = sp.Rational(4, 3) - a**2; p = e/2 - D(a); k = sp.Rational(2, 3) - p; g = e - p/2
al = sp.cosh(r3*th)**(-sp.Rational(4, 3))
z = lambda x: sp.simplify(sp.simplify(x).rewrite(sp.exp)) == 0
print('e = 4/3 sech^2            :', z(e - sp.Rational(4, 3)/sp.cosh(r3*th)**2))
print('p = 2e, gamma = 0         :', z(p - 2*e), z(g))
print('(2.2) stationary          :', z(D(D(p))/2 - sp.Rational(5, 4)*a*D(p) - sp.Rational(3, 2)*k*p))
print('(2.3) stationary          :', z((D(D(al)) - sp.Rational(3, 2)*a*D(al) - 2*k*al)/al))
print('equation of a stationary  :', z(D(D(a))/2 - sp.Rational(5, 4)*a*D(a) + a/2 - sp.Rational(3, 8)*a**3))
am = beta(1/6, .5)/beta(5/6, .5)
s3 = np.sqrt(3.0)
sech = lambda x: 1/np.cosh(x)
mu = lambda x: sech(s3*x)**(1/3)
N0 = quad(mu, -60, 60, limit=400)[0]
av = lambda f: quad(lambda x: f(x)*mu(x), -60, 60, limit=400)[0]/N0
print(f'alpha_m = {am:.5f}; alpha/e^(2/3) = {am/(4/3)**(2/3):.4f};  <alpha> = {av(lambda x: am*sech(s3*x)**(4/3)):.6f}, <e> = {av(lambda x: 4/3*sech(s3*x)**2):.6f}, <V> = {av(lambda x: 2*sech(s3*x)**2):.6f}')

# Part 3: symmetric form  -L -> -f'' + W f  with f = mu^{1/2} h ; finite differences on [-H,H]
H, m = 60.0, 24001
x = np.linspace(-H, H, m); hx = x[1] - x[0]
b = -s3/3*np.tanh(s3*x)                 # drift a/2
W = b**2/4 + 0.5*(-1/np.cosh(s3*x)**2)  # (b^2)/4 + b'/2, b' = -sech^2
Vx = 2*sech(s3*x)**2; alx = am*sech(s3*x)**(4/3)
for dl in (0.3, 0.1, 0.03, 0.01):
    def low(d):
        w, v = eigh_tridiagonal(2/hx**2 + W + d*Vx, -np.ones(m-1)/hx**2, select='i', select_range=(0, 0))
        f = v[:, 0]; return w[0], f*np.sign(f[m//2])
    lam, f = low(dl); lam2, _ = low(2*dl)
    A = np.zeros((3, m)); A[0, 1:] = -1/hx**2; A[2, :-1] = -1/hx**2; A[1] = 2/hx**2 + W + 2*dl*Vx - lam
    gg = solve_banded((1, 1), A, alx*f)
    core = np.abs(x) < 25
    rat = gg[core]/f[core]
    print(f'delta={dl}: lam(delta)={lam:.5f}, lam(2 delta)={lam2:.5f}; limit of the ratio of Theorem 7(b) for T->inf: at the middle {gg[m//2]/f[m//2]:.3f}, sup {rat.max():.3f} at |theta|={abs(x[core][np.argmax(rat)]):.1f};   2/delta={2/dl:.2f}')

print('Theorem 7(a), limits for T->inf with d = kappa alpha: sup g/w_k, where (-L+kappa alpha-lam_w) B = 0, A = (-L+kappa alpha-lam_J)^{-1}(alpha h) ...')
for dl in (0.3, 0.1):
    lamJ = min(1/12, eigh_tridiagonal(2/hx**2 + W + dl*Vx, -np.ones(m-1)/hx**2, select='i', select_range=(0, 0))[0][0])
    out = []
    for kap in (0.003, 0.01, 0.03, 0.1):
        lamw = eigh_tridiagonal(2/hx**2 + W + kap*alx, -np.ones(m-1)/hx**2, select='i', select_range=(0, 0))[0][0]
        out.append(f'kappa={kap}: lam_w={lamw:.4f}, 1/(lam_J-lam_w)=' + (f'{1/(lamJ-lamw):.1f}' if lamw < lamJ - 1e-4 else 'none (unbounded)'))
    print(f'  delta={dl}: lam_J={lamJ:.4f};  ' + ';  '.join(out))
