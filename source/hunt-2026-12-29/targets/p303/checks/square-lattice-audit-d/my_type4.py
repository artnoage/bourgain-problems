"""Independent exact computation for Lemma 10.3(b).  C built over Q(i) with Fractions, then everything also over Q(i) reduced mod p.
No code of the authors used."""
from fractions import Fraction as F
import itertools, sys
import numpy as np
class Qi:
    __slots__=('a','b')
    def __init__(s,a,b=0): s.a=F(a); s.b=F(b)
    def __add__(s,o): o=o if isinstance(o,Qi) else Qi(o); return Qi(s.a+o.a,s.b+o.b)
    __radd__=__add__
    def __neg__(s): return Qi(-s.a,-s.b)
    def __sub__(s,o): o=o if isinstance(o,Qi) else Qi(o); return Qi(s.a-o.a,s.b-o.b)
    def __rsub__(s,o): return Qi(o)-s
    def __mul__(s,o): o=o if isinstance(o,Qi) else Qi(o); return Qi(s.a*o.a-s.b*o.b,s.a*o.b+s.b*o.a)
    __rmul__=__mul__
    def conj(s): return Qi(s.a,-s.b)
    def inv(s): n=s.a**2+s.b**2; return Qi(s.a/n,-s.b/n)
    def __eq__(s,o): o=o if isinstance(o,Qi) else Qi(o); return s.a==o.a and s.b==o.b
    def c(s): return complex(s.a,s.b)
def mm(A,B): return [[sum((A[i][k]*B[k][j] for k in range(len(B))),Qi(0)) for j in range(len(B[0]))] for i in range(len(A))]
def dag(A): return [[A[j][i].conj() for j in range(len(A))] for i in range(len(A[0]))]
def inv(A):
    n=len(A); M=[list(A[i])+[Qi(int(i==j)) for j in range(n)] for i in range(n)]
    for c in range(n):
        p=next(r for r in range(c,n) if not M[r][c]==0); M[c],M[p]=M[p],M[c]
        iv=M[c][c].inv(); M[c]=[x*iv for x in M[c]]
        for r in range(n):
            if r!=c and not M[r][c]==0:
                f=M[r][c]; M[r]=[x-f*y for x,y in zip(M[r],M[c])]
    return [r[n:] for r in M]
def coin(a,b,T):
    """C = phi phi^* + (T+i)(T-i)^{-1} on phi^perp. basis e1=(1,-1,0,0)/s2,e2=(0,0,1,-1)/s2,e0=(b,b,-a,-a)/s2, phi=(a,a,b,b)/s2; the factor 1/s2 squared = 1/2"""
    assert a*a+b*b==1
    I3=[[Qi(int(i==j)) for j in range(3)] for i in range(3)]; ii=Qi(0,1)
    V=mm([[T[i][j]+ii*I3[i][j] for j in range(3)] for i in range(3)],inv([[T[i][j]-ii*I3[i][j] for j in range(3)] for i in range(3)]))
    E=[[Qi(1),Qi(0),Qi(b)],[Qi(-1),Qi(0),Qi(b)],[Qi(0),Qi(1),Qi(-a)],[Qi(0),Qi(-1),Qi(-a)]]; ph=[Qi(a),Qi(a),Qi(b),Qi(b)]
    M=mm(mm(E,V),[[E[i][j].conj() for i in range(4)] for j in range(3)])
    return [[(M[i][j]+ph[i]*ph[j])*Qi(F(1,2)) for j in range(4)] for i in range(4)]
def det(A):
    n=len(A)
    if n==0: return Qi(1)
    if n==1: return A[0][0]
    return sum((Qi((-1)**j)*A[0][j]*det([r[:j]+r[j+1:] for r in A[1:]]) for j in range(n)),Qi(0))
def qform(C):
    q={}
    for S in range(16):
        s=[i for i in range(4) if S>>i&1]; m=det([[C[i][j] for j in s] for i in s])*Qi((-1)**len(s))
        k=(1+(0 in s)-(1 in s),1+(2 in s)-(3 in s),(0 in s)+(2 in s)); q[k]=q.get(k,Qi(0))+m
    return q
def padd(p,r):
    n=max(len(p),len(r)); return [(p[i] if i<len(p) else Qi(0))+(r[i] if i<len(r) else Qi(0)) for i in range(n)]
def pmul(p,r):
    o=[Qi(0)]*(len(p)+len(r)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(r): o[i+j]=o[i+j]+x*y
    return o
def psc(c,p): return [Qi(c)*x for x in p]
def disc(C):
    q=qform(C); g=lambda i,j:[q.get((i,j,k),Qi(0)) for k in range(3)]
    A=[g(i,2) for i in range(3)]; B=[g(i,1) for i in range(3)]; D=[g(i,0) for i in range(3)]
    r=[[Qi(0)]*5 for _ in range(5)]
    for i in range(3):
        for j in range(3): r[i+j]=padd(r[i+j],padd(pmul(B[i],B[j]),psc(-4,pmul(A[i],D[j]))))
    e,d,c,b,a=r
    I=padd(padd(psc(12,pmul(a,e)),psc(-3,pmul(b,d))),pmul(c,c))
    J=padd(padd(padd(psc(72,pmul(pmul(a,c),e)),psc(9,pmul(pmul(b,c),d))),padd(psc(-27,pmul(a,pmul(d,d))),psc(-27,pmul(e,pmul(b,b))))),psc(-2,pmul(c,pmul(c,c))))
    return padd(psc(4,pmul(I,pmul(I,I))),psc(-1,pmul(J,J))),I,J
def modp(poly,p):
    r=next(pow(g,(p-1)//4,p) for g in range(2,50) if pow(g,(p-1)//2,p)==p-1); assert r*r%p==p-1
    out=[]
    for x in poly:
        assert x.a.denominator%p and x.b.denominator%p
        out.append((x.a.numerator*pow(x.a.denominator,-1,p)+r*x.b.numerator*pow(x.b.denominator,-1,p))%p)
    return out
def pt(a,b,tau,x,y,T00):
    T=[[Qi(0),Qi(0,tau),Qi(x[0],y[0])],[Qi(0,-tau),Qi(0),Qi(x[1],y[1])],[Qi(x[0],-y[0]),Qi(x[1],-y[1]),Qi(T00)]]
    return coin(F(a),F(b),T)
if __name__=='__main__':
    from flint import nmod_poly
    pts=[(F(3,5),F(4,5),F(1,2),(F(1,3),F(-2,5)),(F(3,4),F(5,7)),F(-1,6)),
         (F(5,13),F(12,13),F(1,3),(F(2,5),F(1,7)),(F(-1,2),F(3,5)),F(2,7)),
         (F(8,17),F(15,17),F(-3,4),(F(-1,2),F(5,3)),(F(2,3),F(-7,4)),F(3,2)),
         (F(3,5),F(4,5),F(1,2),(F(0),F(0)),(F(1),F(1)),F(0))]
    for P in pts:
        C=pt(*P); U=mm(C,dag(C)); assert all(U[i][j]==int(i==j) for i in range(4) for j in range(4))
        D,I,J=disc(C)
        lo=next(i for i,x in enumerate(D) if not x==0); hi=max(i for i,x in enumerate(D) if not x==0)
        # exact division by (w-1)^4
        q=D[lo:hi+1]; order=0
        while True:
            if not sum(q,Qi(0))==0: break
            # synthetic division by (w-1)
            n=len(q); out=[Qi(0)]*(n-1); c=Qi(0)
            for i in range(n-1,0,-1): c=c+q[i]; out[i-1]=c
            q=out; order+=1
        res=[]
        for p in (1000033,998244353,10**9+9):
            f=nmod_poly(modp(q,p),p); g=f.gcd(f.derivative()); res.append((p,f.degree(),g.degree()))
        rts=np.roots([x.c() for x in q][::-1])
        sep=min(abs(rts[i]-rts[j]) for i in range(len(rts)) for j in range(i))
        print('point',[str(z) for z in (P[0],P[2],*P[3],*P[4],P[5])],'lowest',lo,'top',hi,'order at w=1:',order,'(p,deg,gcd deg)',res,'min root distance %.3e'%sep,'|w-1| min %.3f'%min(abs(rts-1)))
