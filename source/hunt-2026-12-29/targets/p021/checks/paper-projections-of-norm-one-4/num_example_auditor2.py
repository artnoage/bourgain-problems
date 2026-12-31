# Example proposed by auditor 2 for Section 7.1 (half-strip x>0, 0<y<1). Illustration, see Section 13 of AUDIT-PAPER-PROJECTIONS-OF-NORM-ONE-4.md.
# F1 = (z/(z+1))^3 exp(i z^2),  F2 = (z/(z+1))^3 exp(-i (z-i)^2).  Check |F1|+|F2| <= 1 on the boundary, and the exact exponents.
import sympy as sp, numpy as np
x, y = sp.symbols('x y', real=True)
e1 = lambda z: sp.simplify(sp.re(sp.expand(sp.I*z**2)))
e2 = lambda z: sp.simplify(sp.re(sp.expand(-sp.I*(z - sp.I)**2)))
for name, z in (('y=0', x), ('y=1', x + sp.I), ('x=0', sp.I*y)):
    print(name, ' log|exp(i z^2)| =', e1(z), '   log|exp(-i(z-i)^2)| =', e2(z))
def s(z):
    q = np.abs(z/(z + 1))**3
    return q*(np.exp(np.real(1j*z**2)) + np.exp(np.real(-1j*(z - 1j)**2)))
t = np.concatenate([np.linspace(0, 50, 2000001), np.logspace(np.log10(50), 6, 200000)])
print('max on y=0: %.9f, on y=1: %.9f, on x=0: %.6f' % (s(t + 0j).max(), s(t + 1j).max(), s(1j*np.linspace(0, 1, 100001)).max()))
