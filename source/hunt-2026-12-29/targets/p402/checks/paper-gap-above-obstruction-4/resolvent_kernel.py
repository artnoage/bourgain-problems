"""Section 5, Step 5: G_s(rho) = Gamma(s)(2 cosh rho)^(-s) F(s/2,(s+1)/2;s-d/2+1;1/cosh^2 rho) (F regularised) solves
G'' + d coth(rho) G' + s(d-s) G = 0 (radial equation of Delta - s(d-s) on H^(d+1)), and decays like e^(-s rho)."""
from mpmath import mp, mpf, mpc, cosh, coth, gamma, hyp2f1, diff, fabs, exp
mp.dps = 40
def G(s, d): return lambda r: gamma(s)*(2*cosh(r))**(-s)*hyp2f1(s/2, (s+1)/2, s-mpf(d)/2+1, 1/cosh(r)**2)/gamma(s-mpf(d)/2+1)
worst = 0
for d in (1, 2, 3, 5, 7):
    for s in (mpc('1.3', '2.7'), mpc('0.4', '9.1'), mpc('2.9', '0.6')):
        g = G(s, d)
        for r in (mpf('0.7'), mpf('1.9'), mpf('3.2')):
            res = diff(g, r, 2)+d*coth(r)*diff(g, r)+s*(d-s)*g(r); worst = max(worst, fabs(res/g(r)))
        assert fabs(g(mpf(30))*exp(30*s)*gamma(s-mpf(d)/2+1)/gamma(s)-1) < mpf(10)**(-20)
print("largest relative residual of the radial equation:", mp.nstr(worst, 3))
