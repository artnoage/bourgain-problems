"""Independent CAS checks of the identities in Section 6 of the object."""
import sympy as sp
ok = lambda name, e: print(("OK   " if e else "FAIL ") + name, flush=True)
R = sp.Rational
h, w, om, q, z0, z1, z2 = sp.symbols('h w omega q zeta0 zeta1 zeta2')

# --- C_flat ---
n = sp.Matrix([1, 1, 2])/sp.sqrt(6)
Cf = (2*n*n.T-sp.eye(3)).applyfunc(sp.nsimplify)
ok("C_flat = 2nn^T-1", Cf == R(1, 3)*sp.Matrix([[-2, 1, 2], [1, -2, 2], [2, 2, 1]]))
ok("orthogonal, det 1", (Cf*Cf.T == sp.eye(3)) and Cf.det() == 1)

# --- 6.1 ---
c = sp.symbols('c')
ok("6.1: 4(1-c)(1-3c)^2-(1-4c)(2-3c)^2 = 3c^2", sp.expand(4*(1-c)*(1-3*c)**2-(1-4*c)*(2-3*c)**2-3*c**2) == 0)

# --- 6.2 resolvent formula ---
hh = sp.symbols('h0:3'); hd = sp.diag(*hh)
E = sp.diag(*[(1-x)/(1+x) for x in hh])
Hs = (hh[0]+hh[1]+4*hh[2])/6
Res = (sp.eye(3)+hd)/2+(sp.eye(3)-hd)*n*n.T*(sp.eye(3)+hd)/(2*Hs)
ok("resolvent formula", ((sp.eye(3)-E*Cf)*Res).applyfunc(sp.simplify) == sp.eye(3))
v = sp.Matrix([1, -1, 0])/sp.sqrt(2); nu = sp.Matrix([1, 1, -1])/sp.sqrt(3)
P = sp.Matrix.hstack(v, n, nu)
ok("orthonormal basis", (P.T*P).applyfunc(sp.simplify) == sp.eye(3))
ok("v^T h n", sp.simplify((v.T*hd*n)[0]-(hh[0]-hh[1])/sp.sqrt(12)) == 0)
ok("nu^T h n", sp.simplify((nu.T*hd*n)[0]-sp.sqrt(2)*(Hs-hh[2])) == 0)
# matrix entries before averaging: 1/2(1+h)+..., then compare with the claimed integrands + mean-zero parts (h_j-1), (H-1)
G = (P.T*Res*P).applyfunc(sp.simplify)
# averaged: <h_j> = 1. claims:
chk = lambda A, B: sp.simplify(A-B) == 0
# M_nn : integrand (1-H^2)/(2H) + n^T(1+h)n/2 ; mean of n^T(1+h)n/2 is 1
ok("M_nn integrand", chk(G[1, 1], (1+Hs)/2+(1-Hs**2)/(2*Hs)))
ok("M_nunu integrand", chk(G[2, 2], (1+(hh[0]+hh[1]+hh[2])/3)/2-(Hs-hh[2])**2/Hs))
ok("M_nnu integrand", chk(G[1, 2], (n.T*hd*nu)[0]/2+(1-Hs)*(Hs-hh[2])/Hs/sp.sqrt(2)))
ok("M_nun integrand", chk(G[2, 1], (n.T*hd*nu)[0]/2-(Hs-hh[2])*(1+Hs)/Hs/sp.sqrt(2)))
ok("M_vv integrand", chk(G[0, 0], (1+(hh[0]+hh[1])/2)/2-(hh[0]-hh[1])**2/(24*Hs)))
ok("(h0-h1)^2", sp.expand((hh[0]-hh[1])**2-(2*hh[0]**2+2*hh[1]**2-(6*Hs-4*hh[2])**2)) == 0)
be = sp.symbols('beta'); zz = sp.symbols('z')
zet = zz*sp.exp(sp.I*be); hb = (1-zet)/(1+zet)
ok("dh/dbeta=-(i/2)(1-h^2)", sp.simplify(sp.diff(hb, be)+sp.I/2*(1-hb**2)) == 0)

# --- 6.3 ---
H3 = ((1-z0)/(1+z0)+(1-z1)/(1+z1)+4*h)/6
Q_ = z0*z1
K = 1+q+(1-q)/(2*h)
ok("1/H formula", sp.simplify(1/H3-(3/(2*h))*(1-((1-Q_)/(2*h))/(K.subs(q, Q_)+z0+z1))) == 0)
qq = ((1-om)/(1+om))/((1-h)/(1+h))
W2 = ((1-qq)/(2*h))**2/((K.subs(q, qq))**2-4*qq)
ok("W^2", sp.simplify(W2-(om-h)/(om+3*h-4*h**3)) == 0)
D_ = om+3*h-4*h**3
Ycal = (om-h)*D_
# d_omega W = 2h(1-h^2)(omega-h)Y^{-3};  square both sides: (d_om(W^2))^2/(4W^2) = 4h^2(1-h^2)^2(om-h)^2/Ycal^3, sign by W*Y=(om-h)
W2s = (om-h)/D_
# W*dW = (1/2) d(W^2);  W * [2h(1-h^2)(om-h)Y^-3] = 2h(1-h^2)(om-h)*(om-h)/Y^4
ok("d_omega W", sp.simplify(sp.diff(W2s, om)/2-2*h*(1-h**2)*(om-h)**2/Ycal**2) == 0)

def DhY(qpoly, k):      # d_h[q Y^-k] = T Y^-(k+2):  T = q' Ycal - (k/2) q Ycal_h
    return sp.diff(qpoly, h)*Ycal-R(k, 2)*qpoly*sp.diff(Ycal, h)
def DoY(A, k):
    return sp.diff(A, om)*Ycal-R(k, 2)*A*sp.diff(Ycal, om)
# E1:   h^2(om-h) Y^-3 = d_h[(h-om)(2h+om)/(6(1-om^2)) Y^-1]
E1 = h**2*(om-h)-DhY((h-om)*(2*h+om)/(6*(1-om**2)), 1)
ok("(E1)", sp.simplify(sp.together(E1)) == 0)
q1 = (h-om)*(2*h**2-om*h-1)*(8*h**3-om**2*h-5*h-om**3-om)/(3*(1-om**2)**2)
E2 = DoY(om**2-h**2, 3)+R(2, 3)*(om-h)*Ycal-DhY(q1, 3)
ok("(E2)", sp.simplify(sp.together(E2)) == 0)
q2 = 2*(h-om)*(32*h**5-16*om*h**4-4*om**2*h**3-36*h**3-6*om**3*h**2+10*om*h**2+3*om**4*h+4*om**2*h+9*h+4*om**3)/(3*(1-om**2))
E3 = 6*DoY(om*(1-om**2)*(om-h), 3)+8*om*(om**2-h**2)*Ycal-DhY(q2, 3)
ok("(E3)", sp.simplify(sp.together(E3)) == 0)

# J at w=0
expr = (1+h)/((1-h)**2*(1+2*h)**3)
ok("J(w=0) = -1/9", sp.residue(expr, h, 1) == -R(1, 9))
ok("Y at omega=1", sp.expand(Ycal.subs(om, 1)-((1-h)*(1+2*h))**2) == 0)

# ODE in s
s = sp.symbols('s'); Fs = sp.Function('F')
om_ = sp.symbols('omega', positive=True)
F_ = Fs(1-om_**2)
lhs = sp.diff(om_*(1-om_**2)*sp.diff(F_, om_), om_)-R(8, 9)*om_*F_
# compare to 4 om [ s(1-s)F'' + (1-2s)F' - 2/9 F]
x = sp.symbols('x')
f0, f1, f2 = sp.symbols('f0 f1 f2')
def subsF(e):
    e = e.doit()
    # evaluate with a generic test function F = a + b s + c s^2 + d s^3
    return e
a, b, c3, d = sp.symbols('a b c3 d')
Ft = lambda s_: a+b*s_+c3*s_**2+d*s_**3
F1 = Ft(1-om_**2)
lhs = sp.expand(sp.diff(om_*(1-om_**2)*sp.diff(F1, om_), om_)-R(8, 9)*om_*F1)
sv = sp.symbols('sv')
gen = (sv*(1-sv)*sp.diff(Ft(sv), sv, 2)+(1-2*sv)*sp.diff(Ft(sv), sv)-R(2, 9)*Ft(sv)).subs(sv, 1-om_**2)
ok("ODE in the variable s", sp.expand(lhs-4*om_*gen) == 0)

# recursion / Taylor coefficients: compare hypergeometric composition with recursion (6.3)
N = 14
wv = sp.symbols('w')
ser_s = sp.series(4*wv/(1+wv)**2, wv, 0, N).removeO()
coef = [R(1)]
for j in range(1, N):
    coef.append(coef[-1]*(R(1, 3)+j-1)*(R(2, 3)+j-1)/R(j)**2)
Fser = 0; pw = sp.Integer(1)
def trunc(e): 
    p = sp.Poly(sp.expand(e), wv)
    return sum(cc*wv**mm[0] for mm, cc in p.terms() if mm[0] < N)
for j in range(N):
    Fser += coef[j]*pw
    pw = trunc(pw*ser_s)
Fser = trunc(Fser)
Fl = [sp.Poly(Fser, wv).coeff_monomial(wv**l) for l in range(N)]
at = lambda a, i: a[i] if i >= 0 else 0
F2 = [R(1)]; g2 = [R(0)]
for l in range(1, N):
    F2.append((-((l-1)**2-2*(l-1)-R(8, 9))*at(F2, l-1)+((l-2)**2+2*(l-2)-R(8, 9))*at(F2, l-2)+(l-3)**2*at(F2, l-3))/R(l**2))
    g2.append((R(4, 3)*at(F2, l-1)-l*F2[l]+(l-2)*at(F2, l-2)-2*(l-1)*at(g2, l-1)-(l-2)*at(g2, l-2))/R(l))
ok("recursion for F agrees with 2F1(1/3,2/3;1;4w/(1+w)^2)", all(sp.simplify(Fl[l]-F2[l]) == 0 for l in range(N)))
# Gamma from dGamma/domega = -(2/3)F - omega F'
omw = (1-wv)/(1+wv)
# dGamma/dw = dom/dw*(-(2/3)F) - om * dF/dw
rhs = sp.series(sp.diff(omw, wv)*(-R(2, 3))*Fser-omw*sp.diff(Fser, wv), wv, 0, N-1).removeO()
Gs = sp.integrate(sp.expand(rhs), wv)
gl = [sp.Poly(sp.expand(Gs), wv).coeff_monomial(wv**l) for l in range(N-1)]
ok("recursion for Gamma", all(sp.simplify(gl[l]-g2[l]) == 0 for l in range(N-1)))
print("     beta:", [x/2 for x in F2[1:6]]); print("     gamma:", g2[1:6])
