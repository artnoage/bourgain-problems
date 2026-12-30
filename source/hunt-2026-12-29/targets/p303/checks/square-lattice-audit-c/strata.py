"""Exact test (Gaussian rationals) of the strata of R7: order of Disc(w) at w=1 for coins with a prescribed real point k=0, z=1.
ord = number of critical points of w that come together = mu(S,P)+mu(E,P) (if nothing else happens on this level)."""
import itertools, random
from fractions import Fraction as F
class G:
    __slots__=('a','b')
    def __init__(s,a,b=0): s.a=F(a); s.b=F(b)
    def __add__(s,o): o=g(o); return G(s.a+o.a,s.b+o.b)
    __radd__=__add__
    def __neg__(s): return G(-s.a,-s.b)
    def __sub__(s,o): return s+(-g(o))
    def __rsub__(s,o): return g(o)-s
    def __mul__(s,o): o=g(o); return G(s.a*o.a-s.b*o.b,s.a*o.b+s.b*o.a)
    __rmul__=__mul__
    def conj(s): return G(s.a,-s.b)
    def n(s): return s.a*s.a+s.b*s.b
    def inv(s): n=s.n(); return G(s.a/n,-s.b/n)
    def z(s): return s.a==0 and s.b==0
    def __repr__(s): return "%s%+si"%(s.a,s.b)
def g(x): return x if isinstance(x,G) else G(x)
I_=G(0,1)
def mm(A,B): return [[sum((A[i][k]*B[k][j] for k in range(len(B))),G(0)) for j in range(len(B[0]))] for i in range(len(A))]
def ad(A): return [[A[j][i].conj() for j in range(len(A))] for i in range(len(A[0]))]
def add(A,B,t=1): return [[a+g(t)*b for a,b in zip(r,s)] for r,s in zip(A,B)]
def ident(n): return [[G(int(i==j)) for j in range(n)] for i in range(n)]
def inv(A):
    n=len(A); M=[list(r)+e for r,e in zip(A,ident(n))]
    for c in range(n):
        p=next(i for i in range(c,n) if not M[i][c].z()); M[c],M[p]=M[p],M[c]; q=M[c][c].inv(); M[c]=[x*q for x in M[c]]
        for i in range(n):
            if i!=c and not M[i][c].z(): f=M[i][c]; M[i]=[x-f*y for x,y in zip(M[i],M[c])]
    return [r[n:] for r in M]
def det(A):
    n=len(A)
    if n==0: return G(1)
    if n==1: return A[0][0]
    return sum((A[0][j]*det([r[:j]+r[j+1:] for r in A[1:]])*(-1)**j for j in range(n)),G(0))
def pm(p,q):
    r=[G(0)]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        if not a.z():
            for j,b in enumerate(q): r[i+j]=r[i+j]+a*b
    return r
def pa(p,q,t=1):
    n=max(len(p),len(q)); p=p+[G(0)]*(n-len(p)); q=q+[G(0)]*(n-len(q)); return [a+g(t)*b for a,b in zip(p,q)]
def Disc(C):
    EX=[(1,0,0),(-1,0,1),(0,1,0),(0,-1,1)]; co=[[[G(0)]*3 for _ in range(3)] for _ in range(3)]
    for m in range(5):
        for S in itertools.combinations(range(4),m):
            d=det([[C[i][j] for j in S] for i in S]); e=[1,1,0]
            for i in S: e=[a+b for a,b in zip(e,EX[i])]
            co[e[0]][e[1]][e[2]]=co[e[0]][e[1]][e[2]]+d*(-1)**m
    Q=[[G(0)] for _ in range(5)]
    for i in range(3):
        for j in range(3): Q[i+j]=pa(pa(Q[i+j],pm(co[i][1],co[j][1])),pm(co[i][0],co[j][2]),-4)
    e,d,c,b,a=Q
    I=pa(pa(pm(a,e),[G(0)]),[G(0)]); I=[x*12 for x in I]; I=pa(pa(I,pm(b,d),-3),pm(c,c))
    J=[x*72 for x in pm(pm(a,c),e)]; J=pa(J,pm(pm(b,c),d),9); J=pa(J,pm(a,pm(d,d)),-27); J=pa(J,pm(e,pm(b,b)),-27); J=pa(J,pm(c,pm(c,c)),-2)
    return pa([x*4 for x in pm(I,pm(I,I))],pm(J,J),-1)
def order(p,w0=G(1)):
    k=0
    while True:
        # synthetic division by (w-w0)
        r=G(0); q=[]
        for c in reversed(p): r=r*w0+c; q.append(r)
        if not q[-1].z(): return k
        p=list(reversed(q[:-1])); k+=1
        if not p: return None
def unitary_check(C): 
    P=mm(ad(C),C); return all((P[i][j]-int(i==j)).z() for i in range(4) for j in range(4))
R=random.Random(5)
def rr(n=4): return F(R.randint(-9,9),R.randint(1,n))
def rg(): return G(rr(),rr())
def outer(u,v): return [[a*b.conj() for b in v] for a in u]
def ip(u,v): return sum((a.conj()*b for a,b in zip(u,v)),G(0))
def cay(Tm,Pperp,P1):
    """C = 1 on range(P1), (T+i)(T-i)^{-1} on range(Pperp); Tm = T extended by 0"""
    A=add(Tm,[[I_*x for x in r] for r in Pperp]); B=add(add(Tm,[[I_*x for x in r] for r in Pperp],-1),P1); return add(mm(mm(Pperp,A),inv(B)),P1)
def simple(T11,T22,t,tau,x,y,T00,al=F(1,2),be=F(1,2)):
    """normal form 3.1: phi=(al,al,be,be) (2al^2+2be^2=1), T in the basis e_1,e_2,e_0; x+iy given in units of sqrt2"""
    phi=[G(al),G(al),G(be),G(be)]; E1=[G(1),G(-1),G(0),G(0)]; E2=[G(0),G(0),G(1),G(-1)]; E0=[G(be),G(be),G(-al),G(-al)]   # e1=E1/sqrt2, e2=E2/sqrt2, e0=E0
    M=[[G(0)]*4 for _ in range(4)]; h=F(1,2)
    M=add(M,outer(E1,E1),T11*h); M=add(M,outer(E2,E2),T22*h); M=add(M,outer(E1,E2),G(t,tau)*h); M=add(M,outer(E2,E1),G(t,-tau)*h); M=add(M,outer(E0,E0),T00)
    for i,E in enumerate((E1,E2)): c=G(x[i],y[i]); M=add(M,outer(E,E0),c); M=add(M,outer(E0,E),c.conj())   # sqrt2*c * e_i e_0^* = c*E_i E_0^*
    P1=outer(phi,phi); Pp=add(ident(4),P1,-1); return cay(M,Pp,P1)
def unim():
    a,b=R.choice(((3,4),(5,12),(8,15),(7,24),(20,21),(4,3),(12,5))); h=int((a*a+b*b)**.5+.5); return G(F(a*R.choice((-1,1)),h),F(b*R.choice((-1,1)),h))
def orth(v,B):
    """component of v orthogonal to the (mutually orthogonal) vectors in B"""
    for b in B: c=ip(b,v)*(1/ip(b,b).a); v=[x-c*y for x,y in zip(v,b)]
    return v
def double(mode):
    """k=0,z=1 with double eigenvalue 1 on the plane E = span(xi,eta); on E^perp C = (T+i)/(T-i)
    gen: E, T random.  A2/A3: Q_2(k) = det(k.V|_E)/4 degenerate with null vector u: xi critical (|xi_1|=|xi_2|, |xi_3|=|xi_4|), zeta = (u.V)xi orthogonal to E; A3: <zeta,T zeta> = 0.
    Z0: zeta = 0 (xi in span(e_N,e_S), u = (1,0)).  B: E isotropic for c.V-lambda, c = (3,1), lambda = 0"""
    while True:
        v4=lambda: [rg() for _ in range(4)]
        if mode=='gen': xi=v4(); et=orth(v4(),[xi])
        elif mode in ('A2','A3'):
            p,q=rg(),rg(); xi=[p,p*unim(),q,q*unim()]; u=(rr(),rr()); ze=[xi[0]*u[0],xi[1]*(-u[0]),xi[2]*u[1],xi[3]*(-u[1])]
            if xi[0].z() or xi[2].z() or u[0]==0 or u[1]==0: continue
            et=orth(v4(),[xi,ze])
        elif mode=='Z0': q=rg(); xi=[G(0),G(0),q,q*unim()]; et=orth(v4(),[xi])
        elif mode=='B':
            f1,f2=unim(),unim(); a,b=F(1,2),F(3,2)
            if R.random()<.3: a,b=F(1),F(0)
            xi=[G(1),f1*a,G(0),f2*b]; et=orth([G(0),f1*(-b/3),G(1),f2*a],[xi])
        nx,ne=ip(xi,xi).a,ip(et,et).a
        if nx==0 or ne==0: continue
        P1=add([[x*(1/nx) for x in r] for r in outer(xi,xi)],[[x*(1/ne) for x in r] for r in outer(et,et)]); Pp=add(ident(4),P1,-1)
        if mode in ('A2','A3'):
            w=orth(v4(),[xi,et,ze]); c=rg(); T=[[x*c for x in r] for r in outer(ze,w)]; T=add(T,ad(T)); T=add(T,outer(w,w),rr())
            if mode=='A2': T=add(T,outer(ze,ze),F(R.randint(1,9),R.randint(1,9)))
        else:
            H=[v4() for _ in range(4)]; H=add(H,ad(H)); T=mm(mm(Pp,H),Pp)
        return cay(T,Pp,P1)
if __name__=="__main__":
    def show(name,gen,n=6):
        out=[]
        for _ in range(n):
            C=gen(); assert unitary_check(C); out.append(order(Disc(C)))
        print("%-78s ord_{w=1} Disc ="%name,out,flush=True)
    s=lambda: R.choice((-1,1)); q=lambda: F(R.randint(1,9),R.randint(1,5))*s(); ab=lambda: R.choice(((F(1,2),F(1,2)),(F(7,10),F(1,10)),(F(1,10),F(7,10)),(F(17,26),F(7,26))))
    show("simple eigenvalue, generic critical point",lambda: simple(q(),q(),q(),q(),(q(),q()),(q(),q()),q(),*ab()))
    def a2():
        v=(q(),q()); si=s(); return simple(si*v[0]**2,si*v[1]**2,si*v[0]*v[1],q(),(q(),q()),(q(),q()),q(),*ab())
    show("Re T_2 = sigma v v^T  (A_2)",a2)
    show("Re T_2 = 0  (D_4)",lambda: simple(0,0,0,q(),(q(),q()),(q(),q()),q(),*ab()))
    def nr1():
        v=(q(),q()); si=s(); e=q(); return simple(si*v[0]**2,si*v[1]**2,si*v[0]*v[1],q(),(q(),q()),(e*v[0],e*v[1]),2*si*e*e,*ab())
    show("non-reduced, y = eta v, T_00 = sigma eta^2 (eta in units of sqrt2)",nr1)
    def nr1b():
        v=(q(),q()); si=s(); e=q(); return simple(si*v[0]**2,si*v[1]**2,si*v[0]*v[1],q(),(q(),q()),(e*v[0],e*v[1]),2*si*e*e+q(),*ab())
    show("   the same with another T_00: A_3",nr1b)
    def nr2():
        v=(q(),q()); si=s(); e=q(); return simple(si*v[0]**2,si*v[1]**2,si*v[0]*v[1],0,(q(),q()),(e*v[0],e*v[1]),q(),*ab())
    show("non-reduced, tau = 0, y parallel to v",nr2)
    show("non-reduced, t = T_22 = 0, y_2 = 0",lambda: simple(q(),0,0,q(),(q(),q()),(q(),0),q(),*ab()))
    show("double eigenvalue, generic plane E",lambda: double('gen'))
    show("double eigenvalue, Q_2 degenerate, <zeta,T zeta> /= 0",lambda: double('A2'))
    show("double eigenvalue, Q_2 degenerate, <zeta,T zeta> = 0",lambda: double('A3'))
    show("double eigenvalue, zeta = 0, xi in span(e_N,e_S), |xi_N| = |xi_S|",lambda: double('Z0'))
    show("double eigenvalue, E isotropic for c.V-lambda (dependent traceless parts)",lambda: double('B'))
