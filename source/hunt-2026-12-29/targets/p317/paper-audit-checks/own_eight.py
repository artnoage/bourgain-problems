#!/usr/bin/env python3
"""The eight identities (A.cancel), (A.res) as printed in the .tex, formula (A.div), scalar functions, Lemma A.1.
Own code (typed from the .tex, not from check_identity.py)."""
from sympy import symbols, QQ, Rational, simplify, together, factor, integrate, pi, atan, sqrt, limit, diff, series, expand, cancel, nsimplify, S as SS
from sympy.polys.fields import field
import mpmath as mp

F_, X, Y, zz, aa, kk = field("x,y,z,al,ka", QQ)
x, y, z, al, ka = X, Y, zz, aa, kk
t = x**2; q = 1 + t; d = (1 - t)/2; r = 1 + y
m = q*z; sigma = m + d*al; beta = 2 - z; eta = (al + 3*z - 2)/t
x_zx = 2 - al - (3 - t)*z/q               # x z_x = 2 t z'
zp = x_zx/(2*t)
x_alx = (2*t/d)*(al/2 - z - q*zp)

def dx(f):
    return f.diff(x) + f.diff(z)*x_zx/x + f.diff(al)*x_alx/x
def dy(f):
    return f.diff(y)

print("sigma is a constant:", dx(sigma) == 0)

a = x*(1 + (1 - al/2)*y/r) + ka*x*y*q*((4*t + 2)*y + 3*t - 3)/(4*r**2)
b = 3 + (1 - al/2 - z)*y/r + ka*y*((8*t**2 + 4*t)*y + 11*t**2 + 6*t - 1)/(4*r**2)
A = -(al + beta*y)/r**2 - ka*((2*t**2 - t - 1)*y**2 - (t**2 + 9*t + 6)*y + 3 - 3*t**2)/(2*r**3)
B = -x*eta/r**2 + ka*x*((7*t + 1)*y + 15*t + 9)/(2*r**3)
h = sigma - m/r + ka*(q**3/r**2 - q*(q**2 + 12*t)/(4*r))
F = y*h/r

def br(f, s):      # f_[s]
    return -(s*f + x*dx(f))/2 - r*dy(f)

G0 = 1 - x*a + d*dx(a) + 2*x*y*br(a, 1) + (y - d)*b + x*y*dx(b) + 2*y*d*br(b, 2)
G1 = 2*br(a, 1) + dx(b) - 2*x*A + d*dx(A) + 2*x*y*br(A, 4) + (y - 2*d)*B + x*y*dx(B) + 2*y*d*br(B, 5)
G2 = 2*br(A, 4) + dx(B) - A/y
U = A + y*dy(A)
T = y*dy(B)
E0 = 4*y*dy(a) + 2*y*d*B + dx(F)
E1 = 4*y*dy(b) - 2*d*A - 4*x*y*B + 2*br(F, 0)

v = 6*t**2 - 2*t - 1
j0 = 2 + al + (1 - 3*t)*z/q
j = j0 + ka*v
g = 2 + 3*(1 + 5*t)*z/q + (2 - 4*t)*eta
c = al + 3*ka*(1 - t**2)/2
cW = c + (al + g - j0 + ka*((-9*t**2 + 18*t - 15)/2 - v))*y + (g - j0 + ka*(3*t**2 - t - 2 - 2*v))*y**2
cM = d*c + (2*sigma - 2*ka*q**3)*y + (sigma + m + ka*q*(t**2 + 14*t + 1)/4)*y**2
cV = c + (2*beta + ka*(2*t**2 - 9*t - 9))*y + (2*beta - al + ka*(7*t**2 + 6*t + 3)/2)*y**2
cT = x*y*(2*eta - ka*(19*t + 13)) + x*y**2*(2*eta - ka*(7*t + 1))

checks = {
 "G0=0": G0, "G1=0": G1, "E0=0": E0, "E1=0": E1,
 "G2=j/r+cW/(y r^3)": G2 - j/r - cW/(y*r**3),
 "F_y=cM/r^4": dy(F) - cM/r**4,
 "U=-cV/r^4": U + cV/r**4,
 "T=cT/r^4": T - cT/r**4,
}
for n, e in checks.items():
    print("%-22s %s" % (n, e == 0))

# formulas in the variable varsigma = 1/r ("check by hand" paragraph)
sg = 1/r
a2 = x + x*(1 - al/2)*(1 - sg) + ka/4*x*q*(1 - sg)*(4*t + 2 - (t + 5)*sg)
b2 = 3 + (1 - al/2 - z)*(1 - sg) + ka/4*(1 - sg)*(8*t**2 + 4*t + (3*t**2 + 2*t - 1)*sg)
A2 = -al*sg**2 - beta*sg*(1 - sg) - ka/2*sg*((2*t**2 - t - 1)*(1 - sg)**2 - (t**2 + 9*t + 6)*sg*(1 - sg) + 3*(1 - t**2)*sg**2)
B2 = -x*eta*sg**2 + ka/2*x*sg**2*(7*t + 1 + 8*q*sg)
h2 = sigma - m*sg + ka*(q**3*sg**2 - q*(q**2 + 12*t)*sg/4)
print("varsigma forms a,b,A,B,h:", a == a2, b == b2, A == A2, B == B2, h == h2)
# (A.bk): b - k
k = 4 - al/2 - z + ka*(2*t**2 + t)
bk = -(1 - al/2 - z)/r + ka/4*((11*t**2 + 6*t - 1)*y - (8*t**2 + 4*t)*(1 + 2*y))/r**2
print("(A.bk):", b - k == bk)

# ---- scalar functions -------------------------------------------------
from sympy import Symbol
s, T_ = symbols('s t', positive=True)
l = s**2
rho = l*(1 - l)/(1 + l)**2
zi = 4*rho*(1 + T_)/(1 + l*T_)
ali = 8*rho*(3 + T_ - l*(1 - T_))/((1 + l)*(1 + l*T_))
eti = 4*rho*(5 + l)*(1 - l)/((1 + l)*(1 + l*T_))
ll = symbols('l')
print("id1:", expand(4*(1 + ll*T_) - (1 + T_)**2*(1 + ll) - (1 - T_)*(3 + T_ - ll*(1 - T_))) == 0)
print("id2:", expand(2*(3 + T_ - ll*(1 - T_)) + 3*(1 + T_)*(1 + ll) - (9 + ll)*(1 + ll*T_) - T_*(5 + ll)*(1 - ll)) == 0)
# relation t*eta = alpha + 3 z - 2 on the level of integrands: alpha+3z - (value at 0) = t eta
al0 = ali.subs(T_, 0); z0 = zi.subs(T_, 0)
print("integrand of t eta:", simplify(ali + 3*zi - al0 - 3*z0 - T_*eti) == 0)
print("integrand of m(1)-m(t):", simplify(4*rho*(4/(1 + l) - (1 + T_)**2/(1 + l*T_)) - (1 - T_)/2*ali) == 0)
Pi_ = 4*s**3*(3 + T_ - (1 - T_)*s**2)/((1 + s**2)**2*(1 + T_*s**2))
rhsPi = 4*rho*(2*T_*(1 - l)/(1 + l*T_)**2 + 2*(3 + T_ - l*(1 - T_))/((1 + l)*(1 + l*T_)) + (3 - T_)/(1 + l*T_))
print("(A.Pi):", simplify(diff(Pi_, s) - rhsPi) == 0, " Pi(0), Pi(1):", Pi_.subs(s, 0), simplify(Pi_.subs(s, 1)))
print("z' integrand:", simplify(diff(zi, T_) - 4*rho*(1 - l)/(1 + l*T_)**2) == 0)
print("alpha' integrand:", simplify(diff(ali, T_) - 8*rho*(1 - l)**2/((1 + l)*(1 + l*T_)**2)) == 0)
print("eta' integrand:", simplify(diff(eti, T_) + 4*rho*l*(5 + l)*(1 - l)/((1 + l)*(1 + l*T_)**2)) == 0)
def I(e):
    return simplify(integrate(together(e), (s, 0, 1)))
from sympy import Rational as Q_
tab = {
 'z(0)': (I(zi.subs(T_, 0)), 2*pi - 6), 'z(1)': (I(zi.subs(T_, 1)), (4 - pi)/2), "z'(0)": (I(diff(zi, T_).subs(T_, 0)), 6*pi - Q_(56, 3)),
 'al(0)': (I(ali.subs(T_, 0)), 20 - 6*pi), 'al(1)': (I(ali.subs(T_, 1)), Q_(4, 3)), "al'(0)": (I(diff(ali, T_).subs(T_, 0)), Q_(208, 3) - 22*pi),
 'eta(0)': (I(eti.subs(T_, 0)), Q_(40, 3) - 4*pi), 'eta(1)': (I(eti.subs(T_, 1)), Q_(16, 3) - 3*pi/2), "eta'(0)": (I(diff(eti, T_).subs(T_, 0)), Q_(376, 5) - 24*pi)}
for n, (u1, u2) in tab.items():
    print(n, simplify(u1 - u2) == 0, u1, float(u1))
# j0 = 4 - 2 (t z)'   (field identity)
print("j0 = 4-2(tz)':", (j0 - (4 - 2*(z + t*zp))) == 0)
print("k(t) = 4-(sigma-2tz)/(1-t)+...:", (4 - (sigma - 2*t*z)/(1 - t) + ka*(2*t**2 + t)) == k)
tt = symbols('tt')
print("int_t^1 v:", expand(integrate(6*tt**2 - 2*tt - 1, (tt, T_, 1)) - T_*(1 - T_)*(1 + 2*T_)) == 0)
