# Lemma 6.1: I(t)=int_{-1}^{1} F ds, F=l1^i l2^j m1^k m2^n (boundary values from Im s>0 for l, conjugates for m).
# Fit I(t)=sum_{q,p} A_{qp} t^p (log t)^q, read off I(t e^{2 pi i})-I(t), compare with int_0^t (P F) ds.
from mpmath import *
import itertools
mp.dps=70
def I(t,e):
    i,j,k,n=e
    f3=lambda s: log(s)**(i+k)*log(s-t)**(j+n)
    f2=lambda s: log(s)**(i+k)*(log(t-s)+1j*pi)**j*(log(t-s)-1j*pi)**n
    f1=lambda s: (log(-s)+1j*pi)**i*(log(-s)-1j*pi)**k*(log(t-s)+1j*pi)**j*(log(t-s)-1j*pi)**n
    return quad(f1,[-1,-t*8,-t,0])+quad(f2,[0,t/2,t])+quad(f3,[t,2*t,8*t,1])
def P(t,e):
    i,j,k,n=e; T=2j*pi
    def F(l1,l2,m1,m2): return l1**i*l2**j*m1**k*m2**n
    def sh(l1,l2,A,B,a,b): return F(l1+A*T,l2+1j*pi+B*T,l1+a*T,l2-1j*pi+b*T)
    g=lambda s: (lambda l1,l2: sh(l1,l2,1,1,1,1)-sh(l1,l2,0,0,0,0)+sh(l1,l2,0,0,0,1)-sh(l1,l2,1,0,1,1)+sh(l1,l2,1,0,0,0)-sh(l1,l2,1,1,0,1))(log(s),log(t-s))
    return quad(g,[0,t/2,t])
for e in [(0,1,1,0),(1,0,0,1),(1,1,1,0),(0,1,1,1),(1,1,1,1),(2,1,1,1),(1,0,1,0),(1,1,0,0),(0,2,2,1)]:
    Q=sum(e)+1; N=9; pts=[mpf(1)/12*(mpf(3)/4)**(mpf(r)/3) for r in range((Q+1)*(N+1))]
    # I is analytic in t apart from logs; truncation error ~ t^(N+1)
    A=matrix(len(pts),(Q+1)*(N+1)); b=matrix(len(pts),1)
    for r,t in enumerate(pts):
        b[r]=I(t,e)
        for q in range(Q+1):
            for p in range(N+1): A[r,q*(N+1)+p]=t**p*log(t)**q
    x=lu_solve(A,b); t=mpf(1)/60; L=log(t)
    ev=lambda L: sum(x[q*(N+1)+p]*t**p*L**q for q in range(Q+1) for p in range(N+1))
    print(e,'fit:',nstr(ev(L+2j*pi)-ev(L),10),' loop formula:',nstr(P(t,e),10))
