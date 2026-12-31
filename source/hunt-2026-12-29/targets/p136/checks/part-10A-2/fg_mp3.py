"""The case with very small gaps again: finer quadrature, several step sizes (convergence of the second difference)."""
import fg_mp as F, sys
from mpmath import mp, mpf
mp.dps = 62
F.NG = 140
F.NB = 640
def setup2():
    F.setup()
    from mpmath import exp, pi
    F.TS = []; h = mpf(1)/115
    for i in range(-F.NB, F.NB+1):
        t = i*h; s = pi/2*mp.sinh(t); a = 1/(1+exp(-2*s)); b = 1/(1+exp(2*s)); w = h*pi/2*mp.cosh(t)*2*a*b
        if w > mpf(10)**(-mp.dps-8): F.TS.append((a, b, w))
setup2()
I = [mpf(1)/2, mpf(10)**-9, mpf(1)/5, mpf(10)**-6, mpf(1)/4]
h = [mpf(20)/100, mpf(66)/100, mpf(-3)/100, mpf(-47)/100, mpf(-76)/100]
E, aux, J, res = F.solve(I)
A1, E0, H0 = F.coef(E, aux)
print("residual", mp.nstr(res, 3), "trace identity error", mp.nstr(E0-sum(2*mp.pi*(k+1)*I[k] for k in range(5)), 3), flush=True)
f, rho, low, mu = F.formula(E, aux, h)
print("(53.3)", mp.nstr(f, 20), flush=True)
for eps in (mpf(10)**-10, mpf(10)**-11, mpf(10)**-13):
    v = []
    for sgn in (1, -1):
        E2, aux2, _, r2 = F.newton(E, [I[k]+sgn*eps*h[k] for k in range(5)], J=J)
        v.append(F.coef(E2, aux2)[2])
    dd = (v[0]-2*H0+v[1])/eps**2
    print("eps", mp.nstr(eps, 3), " second difference", mp.nstr(dd, 20), " minus (53.3):", mp.nstr(dd-f, 3), flush=True)
