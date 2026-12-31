"""Computer algebra check of the second derivation of Proposition 4 (AUDIT-PLANE-UNIFORM-MODULI-1.md, Section 4): P r, P* rbar, P* alpha, and P + P*."""
import sympy as sp
y = sp.symbols('y', real=True); s = sp.symbols('s', positive=True)
c = sp.Function('c', positive=True)(y); w = sp.Function('w', positive=True)(y); J = sp.Function('J', positive=True)(y)
v = sp.Function('v')(y); d = sp.Function('d')(y); al = sp.Function('al')(y); F = sp.Function('F')(y)
l = sp.sqrt(s*c)
D = lambda f: l*sp.diff(f, y)
L = lambda f: s*sp.diff(c*sp.diff(f, y), y)
a = D(sp.log(c)); k = s*sp.diff(c, y, 2); e = sp.Rational(4, 3) - a**2; p = sp.Rational(2, 3) - k; V = (e + p)/2; g = 1 + k/2 - a**2
r = D(sp.log(J)); q = D(sp.log(w)); rb = D(sp.log(w*l)); rh = r + rb
# time derivatives from the evolution equations (d_n = s d_s, y fixed)
dn_c = s*(c*sp.diff(c, y, 2)/2 - sp.diff(c, y)**2)
dn_logw = L(w)/w - d; dn_logJ = -L(J)/J + v
dn_r = D(dn_logJ) + g/2*r
dn_rb = D(dn_logw + g/2) + g/2*rb
dn_al = L(al) - 2*a*D(al) - 2*k*al                       # (2.3): D^2 - 3/2 a D - 2k  =  L - 2 a D - 2 k
assert sp.simplify(D(D(al)) - sp.Rational(3, 2)*a*D(al) - 2*k*al - dn_al) == 0
assert sp.simplify(g/2 - sp.Rational(1, 2)*(1 + dn_c/c)) == 0
P = lambda f, dnf: dnf + L(f) + 2*r*D(f)
Ps = lambda f, dnf: -dnf + L(f) + 2*q*D(f)
z = lambda x: sp.simplify(sp.expand(sp.simplify(x))) == 0
print('P r      = V/2 r + D v                     :', z(P(r, dn_r) - (V/2*r + D(v))))
print('-P* rbar = V/2 rbar + D(V-2d)/2            :', z(-Ps(rb, dn_rb) - (V/2*rb + D(V - 2*d)/2)))
print('-P* al   = -(2 rbar + a) D al - 2 k al     :', z(-Ps(al, dn_al) - (-(2*rb + a)*D(al) - 2*k*al)))
rho = w*J
print('rho (P+P*) F = 2 d_y(s c rho F_y)          :', z(rho*(P(F, 0) + Ps(F, 0)) - 2*sp.diff(s*c*rho*sp.diff(F, y), y)))
print('P(F^2) = 2 F P F + 2 (DF)^2 (space part)   :', z(P(F**2, 0) - 2*F*P(F, 0) - 2*D(F)**2))
print('-2k + Da = -4/3 + e/2 + p                  :', z(-2*k + D(a) + sp.Rational(4, 3) - e/2 - p))
print('integrand of (3.13): difference is exact   :', z(rho*(-(2*rb + a)*D(al)) - rho*al*(rh*(2*rb + a) + 2*D(rb) + D(a)) + sp.diff(l*rho*(2*rb + a)*al, y)))
print('mutant (must be False)                     :', z(-Ps(rb, dn_rb) - (V*rb + D(V - 2*d)/2)))
