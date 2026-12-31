"""Independent CAS checks of the polynomial identities (Sections 2, 4, 5) of the object."""
import sympy as sp
import itertools

ok = lambda name, e: print(("OK   " if e else "FAIL ") + name, flush=True)

# ---------- Section 2: Hessian determinant ----------
s0, s1, s2, ka, g, e = sp.symbols('s0 s1 s2 kappa g e', real=True)
S = (s0, s1, s2)
e1 = s0+s1+s2; e2 = s0*s1+s1*s2+s2*s0; e3 = s0*s1*s2
b1 = sp.Matrix([1, -1, 0]); b2 = sp.Matrix([0, 1, -1])
Hm = -sp.diag(*S)
Gm = sp.Matrix(2, 2, lambda i, j: ((b1, b2)[i].T*Hm*(b1, b2)[j])[0])
ok("(2.2) det Hessian = e2(s)", sp.expand(Gm.det()-e2) == 0)

# ---------- (4.1): coordinates ----------
x0, x1, y0, y1 = sp.symbols('x0 x1 y0 y1', real=True)
X = [x0, x1, -x0-x1]; Y = [y0, y1, -y0-y1]
B = sp.Matrix(3, 3, lambda i, j: sp.Rational(1, 3)+X[(-i-j) % 3]+Y[(j-i) % 3])
ok("(4.1) row sums", all(sp.expand(sum(B[i, :])-1) == 0 for i in range(3)))
ok("(4.1) col sums", all(sp.expand(sum(B[:, j])-1) == 0 for j in range(3)))
SS = B[0, 0]+B[1, 1]+B[2, 2]
ok("x_j=B_jj-S/3", all(sp.expand(B[j, j]-SS/3-X[j]) == 0 for j in range(3)))
ok("y_0", sp.expand((SS-1)/3-Y[0]) == 0)
ok("y_1", sp.expand((B[0, 1]+B[1, 2]+B[2, 0]-1)/3-Y[1]) == 0)
ok("y_2", sp.expand((B[0, 2]+B[1, 0]+B[2, 1]-1)/3-Y[2]) == 0)
ok("(4.2) eta", sp.expand(B[0, 1]-B[1, 0]-(Y[1]-Y[2])) == 0)
ok("(4.2) 1-S", sp.expand(1-SS+3*Y[0]) == 0)

# ---------- Lemma 5.1(c) ----------
def f_of(B):
    L2 = [B[0, j]*B[1, j] for j in range(3)]
    return sp.expand(4*L2[0]*L2[1]-(L2[2]-L2[0]-L2[1])**2)
f = f_of(B)
nx = sum(v**2 for v in X); ny = sum(v**2 for v in Y)
closed = sp.Rational(1, 27)-(nx+ny)/3+4*(X[0]*X[1]*X[2]+Y[0]*Y[1]*Y[2])-(nx-ny)**2/4
ok("Lemma 5.1(c)", sp.expand(f-closed) == 0)
# f is the same for the other pairs of rows / columns
def f_rows(B, i, k):
    L2 = [B[i, j]*B[k, j] for j in range(3)]
    return sp.expand(4*L2[0]*L2[1]-(L2[2]-L2[0]-L2[1])**2)
ok("f symmetric in the pair of rows", all(sp.expand(f_rows(B, i, k)-f) == 0 for i, k in [(0, 2), (1, 2)]))
ok("f symmetric rows<->columns", sp.expand(f_rows(B.T, 0, 1)-f) == 0)
a, b, c = sp.symbols('a b c', positive=True)
ok("Heron factorisation", sp.expand(4*a**2*b**2-(c**2-a**2-b**2)**2-(a+b+c)*(a+b-c)*(a-b+c)*(-a+b+c)) == 0)

# ---------- Lemma 5.3 ----------
r0, r1, r2 = sp.symbols('r0 r1 r2', real=True)
# parametrise e2(s)=0, e2(r)=0 by s_j = lam*(...) : use elementary symmetric functions
eE, h, gG, k = sp.symbols('E h G k')
# |x|^2 and x0x1x2 in terms of e=e1(s), h=e3(s), with e2(s)=0
t = sp.symbols('t')
# prod(t - s_j^2) from prod(T - s_j)=T^3 - e T^2 + 0*T - h
# elementary symmetric functions of s_j^2: p1 = e^2, p2 = -2 e h, p3 = h^2
P1, P2, P3 = eE**2, -2*eE*h, h**2
m_ = P1/3
nx_ = P1**2-2*P2-2*m_*P1+3*m_**2
xxx = P3-m_*P2+m_**2*P1-m_**3
ok("-|x|^2/2 = -2eh - e^4/3", sp.expand(-nx_/2-(-2*eE*h-eE**4/3)) == 0)
ok("x0x1x2 = h^2+2/3 e^3 h+2/27 e^6", sp.expand(xxx-(h**2+sp.Rational(2, 3)*eE**3*h+sp.Rational(2, 27)*eE**6)) == 0)
sub = {eE: gG, h: k}
ny_ = nx_.subs(sub, simultaneous=True); yyy = xxx.subs(sub, simultaneous=True)
ff = sp.Rational(1, 27)-(nx_+ny_)/3+4*(xxx+yyy)-(nx_-ny_)**2/4
target = 4*(gG*h+eE*k)**2
diff = sp.expand(ff-target)
q, rem = sp.div(sp.Poly(diff, eE), sp.Poly(eE**2+gG**2-1, eE))
ok("Lemma 5.3: f = 4(gh+ek)^2 mod e^2+g^2=1", sp.expand(rem.as_expr()) == 0)
# remark: C_ij = r_{j-i} + i s_{-i-j} unitary
Ss = sp.symbols('s0:3', real=True); Rr = sp.symbols('r0:3', real=True)
CC = sp.Matrix(3, 3, lambda i, j: Rr[(j-i) % 3]+sp.I*Ss[(-i-j) % 3])
U = (CC*CC.H).applyfunc(sp.expand)
print("     remark after 5.3: C C* entries:")
print("     diag", sp.factor(U[0, 0]), "| offdiag", sp.factor(U[0, 1]), "|", sp.factor(U[0, 2]), "|", sp.factor(U[1, 2]))

# ---------- Lemma 4.1 with a symbolic check through numbers; algebra ----------
aa, bb, cc, cd = sp.symbols('A B C cd')   # rho_0^2.. , cd = rho0 rho1 rho2 cos(delta)
eta2 = (1-aa-bb+cc)**2-4*(aa*bb+cc-2*cd)
ok("Lemma 4.1", sp.expand(eta2-((1-aa-bb-cc)**2-4*(aa*bb+bb*cc+cc*aa)+8*cd)) == 0)

# ---------- (4.3) ----------
rho2 = [ka**2+s**2 for s in S]
# product (kappa - i s_j)
pr = sp.expand(sp.prod([ka-sp.I*s for s in S]))
cosd = sp.re(sp.expand((g+sp.I*e1)*pr))
cosd = sp.expand((((g+sp.I*e1)*pr).expand(complex=True)).as_real_imag()[0])
SSS = sum(rho2)
eta2 = (1-SSS)**2-4*(rho2[0]*rho2[1]+rho2[1]*rho2[2]+rho2[2]*rho2[0])+8*cosd
rhs = (g-ka)**2*((g-ka)*(g+3*ka)+4*e2)
diff = sp.expand(eta2-rhs)
q_, rem = sp.div(sp.Poly(diff, g), sp.Poly(g**2+sp.expand(e1**2)-1, g))
ok("(4.3) modulo g^2+e1(s)^2=1", sp.expand(rem.as_expr()) == 0)
# intermediate formulas
d2 = sp.expand(1-SSS-(g**2-3*ka**2+2*e2)); 
ok("1-S = g^2-3k^2+2e2", sp.expand(sp.div(sp.Poly(d2, g), sp.Poly(g**2+sp.expand(e1**2)-1, g))[1].as_expr()) == 0)
ok("rho rho rho cos delta", sp.expand(cosd-(g*ka**3-g*ka*e2+ka**2*e1**2-e1*e3)) == 0)

# ---------- Step 3 ----------
Xx = sp.symbols('X')
# polynomial X^2-(g-k)X-k(g-k)
ok("Step 3 discriminant", sp.expand((g-ka)**2+4*ka*(g-ka)-(g-ka)*(g+3*ka)) == 0)
# ---------- Step 4, D != 0 ----------
m0, m1, m2, D = sp.symbols('m0 m1 m2 D')
M_ = (m0, m1, m2)
sm = [(m+D/m)/2 for m in M_]; sp_ = [(m-D/m)/2 for m in M_]
lhs = sp.prod(sm)-sp.prod(sp_)
Sig = m1*m2/m0+m0*m2/m1+m0*m1/m2
ok("Step 4: e3(s)-e3(s')", sp.simplify(lhs-(D*Sig+D**3/(m0*m1*m2))/4) == 0)
E1, E2, E3 = m0+m1+m2, m0*m1+m1*m2+m2*m0, m0*m1*m2
ok("Step 4: Sigma", sp.simplify(Sig-(E2**2-2*E1*E3)/E3) == 0)
# case kappa'=-kappa: e2=kappa^2
v = ((g-ka)**2*((g-ka)*(g+3*ka)+4*ka**2)-(g**2-ka**2)**2)
ok("Step 4: e2=k^2 => eta^2=(g^2-k^2)^2", sp.expand(v) == 0)
