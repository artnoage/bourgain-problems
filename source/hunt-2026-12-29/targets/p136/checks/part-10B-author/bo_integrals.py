# Exact rational test for BO: J_p(u)=||L_u^{p+1}1||^2 with trigonometric polynomials u.
# (1) dJ_p(u)[H u_xx - (u^2)_x] = 0 ; (2) r_j recursion ; (3) split of dJ_p(u)[psi] into three terms
from fractions import Fraction as Q
import random
random.seed(5)
class C:  # Gaussian rationals
    __slots__=('a','b')
    def __init__(s,a,b=0): s.a=Q(a); s.b=Q(b)
    def __add__(s,o): return C(s.a+o.a,s.b+o.b)
    def __sub__(s,o): return C(s.a-o.a,s.b-o.b)
    def __mul__(s,o): return C(s.a*o.a-s.b*o.b,s.a*o.b+s.b*o.a)
    def conj(s): return C(s.a,-s.b)
    def zero(s): return s.a==0 and s.b==0
def add(f,g,sg=1):
    h=dict(f)
    for k,v in g.items():
        w=C(sg*v.a,sg*v.b); h[k]=h[k]+w if k in h else w
    return {k:v for k,v in h.items() if not v.zero()}
def mul(f,g):
    h={}
    for k,v in f.items():
        for l,w in g.items():
            p=v*w; h[k+l]=h[k+l]+p if k+l in h else p
    return {k:v for k,v in h.items() if not v.zero()}
def P(f): return {k:v for k,v in f.items() if k>=0}
def D(f,m=1): return {k:C(v.a*k**m,v.b*k**m) for k,v in f.items() if k!=0}
def L(u,f): return add(D(f),P(mul(u,f)),-1)
def ip(f,g):
    s=C(0)
    for k,v in f.items():
        if k in g: s=s+v*g[k].conj()
    return s
def dx(f): return {k:C(-v.b*k,v.a*k) for k,v in f.items() if k!=0}
def HT(f): # Hilbert transform: symbol -i sign(k)
    return {k:(C(v.b,-v.a) if k>0 else C(-v.b,v.a)) for k,v in f.items() if k!=0}
def rnd(N):
    u={}
    for k in range(1,N+1):
        z=C(Q(random.randint(-9,9),random.randint(1,5)),Q(random.randint(-9,9),random.randint(1,5)))
        u[k]=z; u[-k]=z.conj()
    return {k:v for k,v in u.items() if not v.zero()}
def chain(u,psi,p):
    w=[P(u)]; wd=[P(psi)]
    for j in range(p):
        wd.append(add(L(u,wd[j]),P(mul(psi,w[j])),-1)); w.append(L(u,w[j]))
    return w,wd
def J(u,p): 
    w,_=chain(u,{},p); return ip(w[p],w[p]).a
ok=True
for p in (3,4,5):
    for N in (2,3,4):
        u=rnd(N)
        X=add(HT(dx(dx(u))),dx(mul(u,u)),-1)
        w,wd=chain(u,X,p)
        d=2*ip(wd[p],w[p]).a
        one={0:C(1)}; f=one
        for _ in range(p+1): f=L(u,f)
        same=(ip(f,f).a==J(u,p))
        # frozen direction psi = d/dx of a random phi
        psi=dx(rnd(N+1)); w,wd=chain(u,psi,p)
        up=P(u); pp=P(psi)
        rp=add(w[p],D(up,p),-1); rdp=add(wd[p],D(pp,p),-1)
        lhs=2*ip(wd[p],w[p]).a
        rhs=2*ip(D(pp,p),D(up,p)).a+2*ip(D(pp,p),rp).a+2*ip(rdp,w[p]).a
        # first term = int d^p psi d^p u
        a=psi;b=u
        for _ in range(p): a=dx(a); b=dx(b)
        first=(ip(a,b).a==2*ip(D(pp,p),D(up,p)).a)
        print(p,N,'dJ along BO =',d,'| J_p=||L^{p+1}1||^2:',same,'| three terms:',lhs==rhs,'| first term:',first)
        ok&=(d==0 and same and lhs==rhs and first)
print('ALL OK' if ok else 'PROBLEM')
