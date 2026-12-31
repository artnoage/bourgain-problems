# Exact (symbolic) check of every identity used in Section 6, and of the identities of Sections 2, 3 on which it rests.
# Written by auditor B from the text only.  All checks are polynomial identities, tested by expand(...) == 0.
from sympy import *

ok = True
def chk(name, expr):
    global ok
    e = expand(expr)
    if e != 0:
        e = simplify(e)
    print(("OK   " if e == 0 else "FAIL ") + name)
    if e != 0:
        ok = False
        print("      remainder:", e)

r0, r1, r2, cb = symbols('r0 r1 r2 cb')          # cb = cos(beta)
e1 = r0**2 + r1**2 + r2**2
e2 = r0**2*r1**2 + r1**2*r2**2 + r2**2*r0**2
g = r0*r1*r2
S = lambda c: (1 - e1)**2 - 4*e2 + 8*g*c

# --- (2.1), (2.2): solve for the moduli from rows/columns having norm one
s = symbols('s')
q = [None]*3
q[0] = (1 + r0**2 - r1**2 - r2**2)/2
q[1] = (1 + r1**2 - r2**2 - r0**2)/2
q[2] = (1 + r2**2 - r0**2 - r1**2)/2
C01, C10, C12, C21, C20, C02 = q[2]+s, q[2]-s, q[0]+s, q[0]-s, q[1]+s, q[1]-s
chk("(2.1) row 0", r0**2 + C01 + C02 - 1)
chk("(2.1) row 1", C10 + r1**2 + C12 - 1)
chk("(2.1) row 2", C20 + C21 + r2**2 - 1)
chk("(2.1) col 0", r0**2 + C10 + C20 - 1)
chk("(2.1) col 1", C01 + r1**2 + C21 - 1)
chk("(2.1) col 2", C02 + C12 + r2**2 - 1)
# |C01 C10|^2 = |c0 c1 - delta conj(c2)|^2 = r0^2 r1^2 + r2^2 - 2 g cos(beta), same for the other two pairs
chk("(2.2) from pair (0,1)", 4*q[2]**2 - 4*(r0**2*r1**2 + r2**2 - 2*g*cb) - S(cb))
chk("(2.2) from pair (1,2)", 4*q[0]**2 - 4*(r1**2*r2**2 + r0**2 - 2*g*cb) - S(cb))
chk("(2.2) from pair (2,0)", 4*q[1]**2 - 4*(r2**2*r0**2 + r1**2 - 2*g*cb) - S(cb))
chk("(2.3) beta=0", S(1) - (1+r0+r1+r2)*(1+r0-r1-r2)*(1-r0+r1-r2)*(1-r0-r1+r2))
chk("(2.3) beta=pi", S(-1) - (1-r0-r1-r2)*(1-r0+r1+r2)*(1+r0-r1+r2)*(1+r0+r1-r2))

# --- (3.4): r_j e^{i phi_j} = lam + i sig_j, sin Theta = V = sum sig_j, cos Theta = K, beta = sum phi - Theta
lam, s0, s1, s2, K = symbols('lam s0 s1 s2 K', real=True)
V_ = s0 + s1 + s2
prod_ = expand((lam + I*s0)*(lam + I*s1)*(lam + I*s2)*(K - I*V_))
gcosb = expand((prod_ + prod_.conjugate())/2) if False else re(prod_)
gcosb = expand(gcosb)
R2 = [lam**2 + s0**2, lam**2 + s1**2, lam**2 + s2**2]
E1 = sum(R2); E2 = R2[0]*R2[1] + R2[1]*R2[2] + R2[2]*R2[0]
S34 = (1 - E1)**2 - 4*E2 + 8*gcosb
eps2 = s0*s1 + s1*s2 + s2*s0
rhs = (K - lam)**2*((K - lam)*(K + 3*lam) + 4*eps2)
# use K^2 = 1 - V^2, i.e. replace "1" by K^2+V^2 in S34 : (1-E1)^2 with 1 = K^2+V^2 ; g cos(beta) is as it stands
S34h = (K**2 + V_**2 - E1)**2 - 4*E2*1 + 8*gcosb
# -4 e2 and 8 g cos(beta) carry no "1"; g cos(beta) has the factor (K - iV) of modulus 1.
diff = expand(S34h - rhs)
# reduce with K^2 = 1 - V^2:
K2 = symbols('K2')
def redK(p):
    p = Poly(expand(p), K)
    out = 0
    for (k,), c in p.terms():
        out += c*(1 - V_**2)**(k//2)*K**(k % 2)
    return expand(out)
chk("(3.4) modulo K^2 = 1 - V^2", redK(S34 - rhs))

# --- region II coordinates (l, t1, t2), t0 = -t1 t2/(t1+t2)
l, t1, t2 = symbols('l t1 t2', positive=True)
t0 = -t1*t2/(t1 + t2)
V = t0 + t1 + t2
qq = -t0*t1*t2
chk("eps2(tau)=0", together(t0*t1 + t1*t2 + t2*t0))
chk("(6.2) V", together(V - (t1**2 + t1*t2 + t2**2)/(t1 + t2)))
RR = [l**2 + t0**2, l**2 + t1**2, l**2 + t2**2]
EE1 = sum(RR); EE2 = RR[0]*RR[1] + RR[1]*RR[2] + RR[2]*RR[0]; GG2 = RR[0]*RR[1]*RR[2]
chk("(6.2) e1", numer(together(EE1 - (V**2 + 3*l**2))))
chk("(6.2) e2", numer(together(EE2 - (2*V*(l**2*V + qq) + 3*l**4))))
chk("(6.2) g^2", numer(together(GG2 - (l**6 + (l**2*V + qq)**2))))
# (6.3) first
Vs, qs, ls = symbols('Vs qs ls')
chk("(6.3) e2^2-4V^2g^2", expand((2*Vs*(ls**2*Vs + qs) + 3*ls**4)**2 - 4*Vs**2*(ls**6 + (ls**2*Vs + qs)**2)
                                   - (9*ls**8 + 8*ls**6*Vs**2 + 12*ls**4*Vs*qs)))
# (6.3) second: multiply by a common factor; a_j = 1/r_j
a0, a1, a2 = 1/r0, 1/r1, 1/r2
chk("(6.3) 4 e1 g^2 - e2^2", numer(together(4*e1*g**2 - e2**2 - g**4*(a0+a1+a2)*(-a0+a1+a2)*(a0-a1+a2)*(a0+a1-a2))))
# (6.4): lam=+-l , eps2=0
for sg, nm in ((1, "(6.4) beta_1"), (-1, "(6.4) beta_3")):
    # g cos(beta) = Re[(K - iV)(sg l^3 + i(l^2 V + q))]
    gc = K*sg*ls**3 + Vs*(ls**2*Vs + qs)
    SS = (1 - (Vs**2 + 3*ls**2))**2 - 4*(2*Vs*(ls**2*Vs + qs) + 3*ls**4) + 8*gc
    rr = (K - sg*ls)**3*(K + 3*sg*ls)
    P = Poly(expand(SS - rr), K); out = 0
    for (k,), c in P.terms():
        out += c*(1 - Vs**2)**(k//2)*K**(k % 2)
    chk(nm, out)
# sin formulas in (a), (b)
chk("(a) g sin(beta_1)", expand(im(expand((K - I*symbols('v', real=True))*(symbols('L', real=True)**3 + I*(symbols('L', real=True)**2*symbols('v', real=True) + symbols('Q', real=True)))))
     - (symbols('L', real=True)**2*symbols('v', real=True)*(K - symbols('L', real=True)) + K*symbols('Q', real=True))))
L, v, Q = symbols('L v Q', real=True)
chk("(b) g sin(beta_3)", expand(im(expand((K - I*v)*(-L**3 + I*(L**2*v + Q)))) - (K*(L**2*v + Q) + v*L**3)))
chk("prod(l + i tau)", numer(together(expand((l + I*t0)*(l + I*t1)*(l + I*t2)) - (l**3 + I*(l**2*V + qq)))))
chk("prod(-l + i tau)", numer(together(expand((-l + I*t0)*(-l + I*t1)*(-l + I*t2)) - (-l**3 + I*(l**2*V + qq)))))
chk("V - tau2 = tau1^2/(tau1+tau2)", numer(together(V - t2 - t1**2/(t1 + t2))))
# (c) S(r, arccos v_M) = (1-e1)^2
chk("(c) S(r, arccos v_M)", numer(together(S(e2/(2*g)) - (1 - e1)**2)))
# (d) sum of (l + i tau_j) = 3 l + i V
chk("(d) sum", numer(together((l+I*t0)+(l+I*t1)+(l+I*t2) - (3*l + I*V))))
# values at r^*
sub = {r0: Rational(1, 3), r1: Rational(2, 3), r2: Rational(2, 3)}
print("r^*: e1,e2,g,v_M,S(r*,0) =", e1.subs(sub), e2.subs(sub), g.subs(sub), (e2/(2*g)).subs(sub), S(1).subs(sub))
print("x^*: V =", V.subs({t1: Rational(2, 3), t2: Rational(2, 3)}), " tau0 =", t0.subs({t1: Rational(2, 3), t2: Rational(2, 3)}))
print("ALL OK" if ok else "SOMETHING FAILED")
