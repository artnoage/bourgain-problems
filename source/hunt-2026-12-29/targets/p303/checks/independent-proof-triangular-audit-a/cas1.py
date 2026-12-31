# Exact (symbolic) checks of the identities in Sections 1-4. Independent of the author's verify.py.
import sympy as sp

ok = []
def chk(name, expr):
    e = sp.simplify(sp.expand(expr))
    good = (e == 0)
    ok.append((name, good))
    print(("OK   " if good else "FAIL ") + name, "" if good else e)

# ---------- (2.2) equivalent forms, (2.3) factorisations
r0, r1, r2, cb = sp.symbols('r0 r1 r2 cb', real=True)
e1 = r0**2 + r1**2 + r2**2
e2 = r0**2*r1**2 + r1**2*r2**2 + r2**2*r0**2
g = r0*r1*r2
S = (1-e1)**2 - 4*e2 + 8*g*cb
q = lambda a, b, c: sp.Rational(1, 2)*(1 + a**2 - b**2 - c**2)
q0, q1, q2 = q(r0, r1, r2), q(r1, r0, r2), q(r2, r0, r1)
chk("(2.2) via index 2", 4*(q2**2 - (r0**2*r1**2 + r2**2 - 2*g*cb)) - S)
chk("(2.2) via index 0", 4*(q0**2 - (r1**2*r2**2 + r0**2 - 2*g*cb)) - S)
chk("(2.2) via index 1", 4*(q1**2 - (r0**2*r2**2 + r1**2 - 2*g*cb)) - S)
S0 = (1+r0+r1+r2)*(1+r0-r1-r2)*(1-r0+r1-r2)*(1-r0-r1+r2)
Sp = (1-r0-r1-r2)*(1-r0+r1+r2)*(1+r0-r1+r2)*(1+r0+r1-r2)
chk("(2.3) beta=0", S.subs(cb, 1) - S0)
chk("(2.3) beta=pi", S.subs(cb, -1) - Sp)

# ---------- (3.2): generic check of the characteristic polynomial identity for a unitary matrix:
# det(1-zV) = 1 - z tr V + z^2 delta conj(tr V) - z^3 delta : use the principal minors = delta*conj(V_jj)
# done numerically with exact rational unitary matrices (Cayley transform)
import random
random.seed(5)
def rat(): return sp.Rational(random.randint(-9, 9), random.randint(1, 7))
def cayley():
    a = [rat() for _ in range(9)]
    H = sp.Matrix([[a[0], a[1]+sp.I*a[2], a[3]+sp.I*a[4]],
                   [a[1]-sp.I*a[2], a[5], a[6]+sp.I*a[7]],
                   [a[3]-sp.I*a[4], a[6]-sp.I*a[7], a[8]]])
    I3 = sp.eye(3)
    U = (I3 + sp.I*H) * (I3 - sp.I*H).inv()
    return U.applyfunc(lambda x: sp.nsimplify(sp.expand(sp.simplify(x))))
for t in range(3):
    U = cayley()
    I3 = sp.eye(3)
    chk("unitary %d" % t, sum(sp.Abs(x)**2 for x in list((U*U.H - I3))) )
    de = sp.simplify(U.det())
    z = sp.symbols('z')
    lhs = (I3 - z*U).det()
    rhs = 1 - z*sum(U[j, j] for j in range(3)) + z**2*de*sum(sp.conjugate(U[j, j]) for j in range(3)) - z**3*de
    chk("det(1-zV) formula %d" % t, sp.expand(lhs-rhs))
    # (2.1)
    p = lambda i, j: sp.expand(U[i, j]*sp.conjugate(U[i, j]))
    s1 = p(0, 1)-p(1, 0); s2 = p(1, 2)-p(2, 1); s3 = p(2, 0)-p(0, 2)
    chk("2s equal (a) %d" % t, s1-s2); chk("2s equal (b) %d" % t, s1-s3)
    R2 = [p(j, j) for j in range(3)]
    qq = [sp.Rational(1, 2)*(1+2*R2[j]-sum(R2)) for j in range(3)]
    ss = s1/2
    chk("(2.1) %d" % t, sp.Abs(p(0, 1)-qq[2]-ss)+sp.Abs(p(1, 2)-qq[0]-ss)+sp.Abs(p(2, 0)-qq[1]-ss))
    E1 = sum(R2); E2 = R2[0]*R2[1]+R2[1]*R2[2]+R2[2]*R2[0]
    gcb = sp.re(sp.expand(de*sp.conjugate(U[0, 0]*U[1, 1]*U[2, 2])))
    chk("(2.2) %d" % t, 4*ss**2-((1-E1)**2-4*E2+8*gcb))

# ---------- (3.4)
la, s0, s1_, s2_, K, V = sp.symbols('lambda sigma0 sigma1 sigma2 K V', real=True)
V_ = s0+s1_+s2_
eps2 = s0*s1_+s1_*s2_+s2_*s0
prod = sp.expand((K-sp.I*V_)*(la+sp.I*s0)*(la+sp.I*s1_)*(la+sp.I*s2_))
gcosb = sp.re(sp.expand(prod))
R2 = [la**2+s0**2, la**2+s1_**2, la**2+s2_**2]
E1 = sum(R2); E2 = R2[0]*R2[1]+R2[1]*R2[2]+R2[2]*R2[0]
S34 = (1-E1)**2-4*E2+8*gcosb
rhs = (K-la)**2*((K-la)*(K+3*la)+4*eps2)
diff = sp.expand(S34-rhs)
# reduce with 1 = K^2+V^2 : replace the constants 1 -> K^2+V_^2 in (1-E1)
S34h = (K**2+V_**2-E1)**2-4*E2+8*gcosb
chk("(3.4) with 1=K^2+V^2", S34h-rhs)

# ---------- Lemma 2: the factorisation with the three-term factors
x1, x2 = sp.symbols('x1 x2')
R0, Rr1, Rr2 = sp.symbols('R0 R1 R2', positive=True)
for kap in (1, -1):
    om = sp.I*kap
    vM = (R0**2*Rr1**2+Rr1**2*Rr2**2+Rr2**2*R0**2)/(2*R0*Rr1*Rr2)
    v = kap*vM
    F = R0*(om/(x1*x2)-x1*x2/om)+Rr1*(x1-1/x1)+Rr2*(x2-1/x2)-2*sp.I*v
    a = 1; cp = R0*om/a; bp = -Rr1/a
    c = Rr2/bp; b = -Rr2/cp; ap = Rr1/b
    chk("Lemma2 ca' = -r0/omega (kappa=%d)" % kap, c*ap+R0/om)
    fac = (a+b*x1+c*x1*x2)*(ap+bp/x1+cp/(x1*x2))
    chk("Lemma2 factorisation (kappa=%d)" % kap, F-fac)

# ---------- Lemma 3: formulas in terms of l, tau1, tau2
l, t1, t2 = sp.symbols('ell tau1 tau2', positive=True)
t0 = -t1*t2/(t1+t2)
VV = t0+t1+t2; qv = -t0*t1*t2
chk("eps2(tau)=0", t0*t1+t1*t2+t2*t0)
chk("V = t2 + t1^2/(t1+t2)", VV-(t2+t1**2/(t1+t2)))
P = sp.expand((l+sp.I*t0)*(l+sp.I*t1)*(l+sp.I*t2))
chk("prod(l+i tau) = l^3+i(l^2 V+q)", sp.simplify(P-(l**3+sp.I*(l**2*VV+qv))))
P = sp.expand((-l+sp.I*t0)*(-l+sp.I*t1)*(-l+sp.I*t2))
chk("prod(-l+i tau) = -l^3+i(l^2 V+q)", sp.simplify(P-(-l**3+sp.I*(l**2*VV+qv))))
# (6.2)
RR = [l**2+t0**2, l**2+t1**2, l**2+t2**2]
E1 = sum(RR); E2 = RR[0]*RR[1]+RR[1]*RR[2]+RR[2]*RR[0]; G2 = RR[0]*RR[1]*RR[2]
chk("(6.2) e1", E1-(VV**2+3*l**2)); chk("(6.2) e2", E2-(2*VV*(l**2*VV+qv)+3*l**4)); chk("(6.2) g^2", G2-(l**6+(l**2*VV+qv)**2))
chk("(6.2) V", VV-(t1**2+t1*t2+t2**2)/(t1+t2))
chk("(6.3) first", E2**2-4*VV**2*G2-(9*l**8+8*l**6*VV**2+12*l**4*VV*qv))
print(sum(1 for n, g_ in ok if g_), "of", len(ok), "ok")
