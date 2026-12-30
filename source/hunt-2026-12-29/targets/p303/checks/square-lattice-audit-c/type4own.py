"""Own exact check of Lemma 10.3(b).  Everything in Q(i) (no reduction modulo a prime for Disc), arithmetic of strata.py (first audit), other parameter values than the author.
1. For several rational parameters pi: C(pi) is unitary, w^4 (w-1)^4 | Disc, exact order at w=1, degree, and D_pi is squarefree (exact gcd over Q(i)).
2. The author's coin (a=3/5, b=4/5, tau=1/2, x=(1/3,-2/5), y=(3/4,5/7), T00=-1/6): the same.
3. (M1)-(M4) for these coins, so that they are really coins of M^0 with a type IV fibre."""
import os, sys, random, itertools
OLD=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,OLD)
from fractions import Fraction as F
from strata import *
def simple2(a,b,tau,x,y,T00):
    """phi = (a,a,b,b)/sqrt2 with rational a,b: C = B K B^T with B = (e1,e2,e0,phi), entries in Q(i)"""
    T=[[G(0),G(0,tau),G(x[0],y[0])],[G(0,-tau),G(0),G(x[1],y[1])],[G(x[0],-y[0]),G(x[1],-y[1]),G(T00)]]
    A=[[T[i][j]+(I_ if i==j else 0) for j in range(3)] for i in range(3)]; B=[[T[i][j]-(I_ if i==j else 0) for j in range(3)] for i in range(3)]; V=mm(A,inv(B))
    K=[[V[i][j] if i<3 and j<3 else G(int(i==j)) for j in range(4)] for i in range(4)]
    R=[[G(1),G(0),G(b),G(a)],[G(-1),G(0),G(b),G(a)],[G(0),G(1),G(-a),G(b)],[G(0),G(-1),G(-a),G(b)]]; Rt=[list(r) for r in zip(*R)]
    return [[z*F(1,2) for z in r] for r in mm(mm(R,K),Rt)]
def trim(p):
    while p and p[-1].z(): p=p[:-1]
    return p
def pmod(p,q):
    p=list(p); iq=q[-1].inv()
    while len(p)>=len(q):
        t=p[-1]*iq; s=len(p)-len(q)
        for j,v in enumerate(q): p[s+j]=p[s+j]-t*v
        assert p[-1].z(); p=trim(p[:-1])
        if not p: return []
    return p
def monic(p): i=p[-1].inv(); return [i*c for c in p]
def gcd(p,q):
    p,q=trim(p),trim(q)
    while q: p,q=q,(lambda r: monic(r) if r else r)(pmod(p,q))
    return p
def divw1(p):
    r=G(0); q=[]
    for c in reversed(p): r=r+c; q.append(r)
    assert q[-1].z(); return list(reversed(q[:-1]))
def mi(C,I,K): return det([[C[i][k] for k in K] for i in I])
def inM0(C):
    m1=[mi(C,I,I) for I in ((0,2),(0,3),(1,2),(1,3))]; m2=[C[i][j] for i in (0,1) for j in (2,3)]+[C[j][i] for i in (0,1) for j in (2,3)]+[mi(C,(0,2),(1,2)),mi(C,(1,2),(0,2)),mi(C,(2,0),(3,0)),mi(C,(3,0),(2,0))]
    return all(not v.z() for v in m1+m2) and not all(C[i][j].z() for i in (0,1) for j in (0,1))
def report(name,C):
    assert unitary_check(C); D=trim(Disc(C)); lo=next(i for i,c in enumerate(D) if not c.z()); o=order(D); R=D[lo:]
    for _ in range(o): R=divw1(R)
    g_=gcd(R,[c*k for k,c in enumerate(R)][1:]); print(name,"| lowest exponent",lo,"degree",len(D)-1,"order at w=1:",o,"degree of D_pi",len(R)-1,"degree of gcd(D_pi,D_pi')",len(g_)-1,"| (M1),(M2),(M4):",inM0(C),flush=True); return len(g_)-1
if __name__=="__main__":
    report("author's coin",simple2(F(3,5),F(4,5),F(1,2),(F(1,3),F(-2,5)),(F(3,4),F(5,7)),F(-1,6)))
    R=random.Random(7); q=lambda: F(R.randint(1,9),R.randint(1,7))*R.choice((-1,1)); ab=((3,4,5),(5,12,13),(8,15,17),(12,5,13),(21,20,29))
    for k in range(6):
        a,b,c=R.choice(ab); report("random coin %d"%k,simple2(F(a,c),F(b,c),q(),(q(),q()),(q(),q()),q()))
    # degenerate parameters: tau y1 y2 = 0
    report("y_1 = 0",simple2(F(3,5),F(4,5),q(),(q(),q()),(F(0),q()),q())); report("y = 0",simple2(F(3,5),F(4,5),q(),(q(),q()),(F(0),F(0)),q())); 
