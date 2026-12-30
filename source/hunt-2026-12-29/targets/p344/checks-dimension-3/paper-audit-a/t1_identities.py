# Exact checks (sympy / rational arithmetic) of the algebraic identities of Sections 2, 3, 5
import sympy as sp, random
from sympy import Rational as Q
random.seed(1)
def rr(): return Q(random.randint(-20,20), random.randint(1,9))
ok=True
for trial in range(40):
    B=sp.zeros(3,3)
    for a in range(3):
        for b in range(a,3):
            B[a,b]=B[b,a]=rr()
    g0=sp.Matrix([rr() for _ in range(3)]); w0=rr(); beta=Q(random.randint(1,9),10); i=random.randint(0,2)
    e=sp.zeros(3,1); e[i]=1
    g=lambda z: B*z+g0
    w=lambda z: z[i]/beta+2*(g0.T*z)[0]+(z.T*B*z)[0]+w0
    z=sp.Matrix([rr() for _ in range(3)]); zp=sp.Matrix([rr() for _ in range(3)])
    # (3.7) defect
    lhs=((e+beta*(g(z)+g(zp))).T*(z-zp))[0]; rhs=beta*(w(z)-w(zp))
    ok&=sp.simplify(lhs-rhs)==0
    # (5.4) defect2
    gb=sp.Matrix([rr() for _ in range(3)]); n=e+2*beta*gb
    lhs=(n.T*(z-zp))[0]; rhs=-beta*(((g(z)-gb)+(g(zp)-gb)).T*(z-zp))[0]+beta*(w(z)-w(zp))
    ok&=sp.simplify(lhs-rhs)==0
    # Lemma 5.3 formula: z0 reference, gA, R
    R=Q(random.randint(1,9),7); gA=sp.Matrix([rr() for _ in range(3)]); nA=e+2*beta*gA
    zeta=(z-zp)/R
    lhs=(nA.T*(z-zp))[0]/(beta*R**2)
    rhs=2*(((gA-g(zp))/R).T*zeta)[0]-(zeta.T*B*zeta)[0]+(w(z)-w(zp))/R**2
    ok&=sp.simplify(lhs-rhs)==0
print('(3.7), (5.4), Lemma 5.3 identity over Q, 40 random cases:',ok)

# (S2) consistency: B=LL^T, T, D0; g=g*+L xi/D0, w=(|xi|^2-eta)/D0^2 have the form (3.6) with index i iff third row of T is -D0^2(e_i/beta_i+2 g*)
ok=True
for trial in range(20):
    L=sp.Matrix(3,2,lambda a,b: rr()); D0=Q(random.randint(1,9),3); gs=sp.Matrix([rr() for _ in range(3)])
    beta=Q(random.randint(1,9),10); i=random.randint(0,2); e=sp.zeros(3,1); e[i]=1
    zeta=sp.Matrix([rr() for _ in range(3)])
    T=sp.zeros(3,3); T[:2,:]=D0*L.T; T[2,:]=-(D0**2)*(e/beta+2*gs).T
    z=sp.Matrix(sp.symbols('z1:4'))
    v=T*z+zeta; xi=v[:2,:]; eta=v[2]
    g=gs+L*xi/D0; w=(xi.dot(xi)-eta)/D0**2
    B=L*L.T; g0=gs+L*zeta[:2,:]/D0
    ok&=sp.simplify(g-(B*z+g0))==sp.zeros(3,1)
    ww=z[i]/beta+2*(g0.T*z)[0]+(z.T*B*z)[0]
    d=sp.expand(w-ww); ok&=(d.free_symbols==set())
print('(S2) is consistent with (3.6), T third row = -D0^2(e_i/beta_i+2g*), 20 random cases:',ok)

# torus phase identity of Lemma 2.1
ok=True
for trial in range(20):
    S=sp.Matrix(2,2,lambda a,b: rr()); 
    if S.det()==0: continue
    NS=Q(random.randint(1,30),4); h=sp.Matrix([Q(1,2),Q(1,2)]); k=sp.Matrix([random.randint(-9,9),random.randint(-9,9)])
    x=sp.Matrix([rr(),rr()]); x3=rr()
    xi=S*k/NS+h
    ph=(x.T*xi)[0]+x3*xi.dot(xi)
    y=S.T*(x+2*x3*h)/NS; t=x3/NS**2
    Sk=S*k
    ph2=(k.T*y)[0]+t*Sk.dot(Sk)+(x.T*h)[0]+x3*h.dot(h)
    ok&=sp.simplify(ph-ph2)==0
print('phase identity of Lemma 2.1, exact:',ok)
