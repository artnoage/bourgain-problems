#!/usr/bin/env python3
"""Own exact check of the algebra of Appendix A (does not use check_identity.py).

Field: Q(u,P,Q,Qb,R,Rb,Sb,s,z,al,ka), s = sqrt(W), Pb = (s^2-u^2)/(2P).
Derivation Db = d1 + i d2 :
   Db u = Pb, Db P = -u, Db Pb = Qb, Db Q = -P, Db Qb = Rb, Db R = -Q, Db Rb = Sb,
   Db s = (Db W)/(2s) = Qb*P/s     (since D W = 2 Q Pb)
   Db z(t) = z'(t) Db t, Db al(t) = al'(t) Db t,  t = u^2/s^2.
   div V = Re(Db V) = (Db V + conj(Db V))/2, where conj swaps P<->Pb, Q<->Qb, R<->Rb.
"""
from sympy import symbols, QQ, ZZ, Rational
from sympy.polys.fields import field
import time, sys

K, u, P, Q, Qb, R, Rb, Sb, S_, s, z, al, ka = field("u,P,Q,Qb,R,Rb,Sb,S,s,z,al,ka", QQ)
gens = [u, P, Q, Qb, R, Rb, Sb, S_, s, z, al, ka]
half = QQ(1, 2)

Pb = (s**2 - u**2)/(2*P)
W = s**2
t = u**2/W
q = 1 + t
d = (1 - t)/2
m = q*z
sigma = m + d*al
beta = 2 - z
eta = (al + 3*z - 2)/t

# derivatives in t, from (A.ode)
zp = (2 - al - (3 - t)*z/q)/(2*t)
alp = (al/2 - z - q*zp)/d

def diffgen(f, g):
    return f.diff(g)

def Db(f):
    Dbu = Pb
    DbP = -u
    DbQ = -P
    DbQb = Rb
    DbR = -Q
    DbRb = Sb
    Dbs = Qb*P/s
    Dbt = 2*u*Dbu/W - u**2*(2*Qb*P)/W**2
    return (f.diff(u)*Dbu + f.diff(P)*DbP + f.diff(Q)*DbQ + f.diff(Qb)*DbQb + f.diff(R)*DbR
            + f.diff(Rb)*DbRb + f.diff(s)*Dbs + f.diff(z)*zp*Dbt + f.diff(al)*alp*Dbt)

def conj(f):
    """complex conjugation: P<->Pb, Q<->Qb, R<->Rb, S<->Sb (u,s,z,al,ka real)."""
    num, den = f.numer, f.denom
    def sub(poly):
        # evaluate polynomial with substituted generators
        vals = [u, Pb, Qb, Q, Rb, R, S_, Sb, s, z, al, ka]
        res = K(0)
        for mon, co in poly.terms():
            term = K(co)
            for e, v in zip(mon, vals):
                if e:
                    term = term * v**e
            res += term
        return res
    return sub(num)/sub(den)

def at_W1(f):
    """evaluate at s = 1"""
    n = f.numer.compose(K.ring.gens[8], K.ring(1))
    dd = f.denom.compose(K.ring.gens[8], K.ring(1))
    return K(n)/K(dd)

t0 = time.time()
x = u/s
y = Q*Qb/W
r = 1 + y
Z = W + Q*Qb
om = ((Q*Pb**2 + Qb*P**2)/2 - u*Q*Qb)/s**3
L = R*Qb + Q*Pb

a = x*(1 + (1 - al/2)*y/r) + ka*x*y*q*((4*t + 2)*y + 3*t - 3)/(4*r**2)
b = 3 + (1 - al/2 - z)*y/r + ka*y*((8*t**2 + 4*t)*y + 11*t**2 + 6*t - 1)/(4*r**2)
A = -(al + beta*y)/r**2 - ka*((2*t**2 - t - 1)*y**2 - (t**2 + 9*t + 6)*y + 3 - 3*t**2)/(2*r**3)
B = -x*eta/r**2 + ka*x*((7*t + 1)*y + 15*t + 9)/(2*r**3)
h = sigma - m/r + ka*(q**3/r**2 - q*(q**2 + 12*t)/(4*r))

J1 = (a + A*om)*P/s
J2 = (b + B*om)*Q*Pb/W
J3 = h*L/(4*Z)
print("fields built", time.time() - t0); sys.stdout.flush()

v = 6*t**2 - 2*t - 1
j0 = 2 + al + (1 - 3*t)*z/q
j = j0 + ka*v
k = 4 - al/2 - z + ka*(2*t**2 + t)

def divergence(V):
    w = at_W1(Db(V))
    return w

def re(w):
    # w given at s=1; its conjugate evaluated at s=1
    return (w + at_W1(conj(w)))/2

divs = []
for V in (J1, J2, J3):
    w = Db(V)
    w1 = at_W1(w)
    wc = at_W1(conj(w))
    divs.append((w1 + wc)/2)
    print("  one term done", time.time() - t0); sys.stdout.flush()
divJ = divs[0] + divs[1] + divs[2]

# quantities of (A.quad) at W = 1
g = 2 + 3*(1 + 5*t)*z/q + (2 - 4*t)*eta
c = al + 3*ka*(1 - t**2)/2
cW = c + (al + g - j0 + ka*((-9*t**2 + 18*t - 15)/2 - v))*y + (g - j0 + ka*(3*t**2 - t - 2 - 2*v))*y**2
cM = d*c + (2*sigma - 2*ka*q**3)*y + (sigma + m + ka*q*(t**2 + 14*t + 1)/4)*y**2
cV = c + (2*beta + ka*(2*t**2 - 9*t - 9))*y + (2*beta - al + ka*(7*t**2 + 6*t + 3)/2)*y**2
cT = x*y*(2*eta - ka*(19*t + 13)) + x*y**2*(2*eta - ka*(7*t + 1))

Lb = Rb*Q + Qb*P
ReLb = lambda X, Xb: (Lb*X + L*Xb)/2
rhs = (j*om**2/r + cW*om**2/(y*r**3) + cM*L*Lb/(4*y*r**4)
       + om/(y*r**4)*(-cV*ReLb(P, Pb) + cT*ReLb(Q*Pb, Qb*P)))
diff = 1 + divJ - at_W1(rhs)
print("identity (A.quad) from the definition of J: difference =", diff, "  time", time.time() - t0)

# K field
KK = -k*(u*P + Q*Pb)/W
w = Db(KK)
divK = (at_W1(w) + at_W1(conj(w)))/2
diffK = divK - at_W1(j*(t*(1 + y) + 2*x*om))
print("identity (A.J2): difference =", diffK)

# (A.J3):   4 t^2 det H = t(1+y) + 2 x om,  H = Hessian log|u|
p = P/u; pb = Pb/u
D2g = Q/u - p**2; D2gb = Qb/u - pb**2
trH = -1 - p*pb
detH = (trH**2 - D2g*D2gb)/4
print("identity (A.J3): difference =", at_W1(4*t**2*detH - (t*(1 + y) + 2*x*om)))

# control: perturb one coefficient
bad = 1 + divJ - at_W1(rhs + ka*x*y/r**5)
print("control (must be nonzero):", bad != 0)
