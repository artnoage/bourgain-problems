# Exact test of Section 4.5: parametrisation D=hmn, g=hs, translation by xi0, (4.11), orders after translation.
from fractions import Fraction as F
from math import gcd
def order(x): return (x % 1).denominator
def lcm(a,b): return a*b//gcd(a,b)
def Xi(R): return [F(c,n) for n in range(R,2*R) for c in range(n) if gcd(c,n)==1]
def tau(n): return sum(1 for d in range(1,n+1) if n%d==0)
def test(R, squarefree=False):
    S = Xi(R)
    if squarefree:
        def sf(n):
            return all(n%(p*p) for p in range(2,int(n**.5)+1))
        S = [x for x in S if sf(x.denominator)]
    Sset=set(S); lams = {}
    for x in S:
        for y in S:
            l=(x-y)%1; lams.setdefault(l,[]).append(x)
    nchecks=0; maxtr=0
    for l0,xs in lams.items():
        D=order(l0); triples={}
        for xi in xs:
            q1=order(xi); q2=order(xi-l0); g=gcd(q1,q2); m,n=q1//g,q2//g
            assert D%(m*n)==0
            h=D//(m*n); assert g%h==0
            s=g//h; assert q1==h*s*m and q2==h*s*n and F(1,2)<F(m,n)<2
            triples.setdefault((h,m,n),[]).append((xi,s))
        maxtr=max(maxtr,len(triples)/tau(D)**2)
        for (h,m,n),L in triples.items():
            SS=F(R,h*m)
            assert h*SS*SS==F(R*R*n,D*m)
            xi0=None
            for c in range(h*m):
                t=F(c,h*m)
                if order(t-l0) and (h*n)%order(t-l0)==0: xi0=t;break
            assert xi0 is not None
            for xi,s in L:
                assert SS<=s<2*SS and SS>F(1,2)
                assert (h*s*(xi-xi0))%1==0
                if squarefree: assert sf(order(xi-xi0)) and (sf(h))
                nchecks+=1
    print("R=",R,"squarefree" if squarefree else "all","translates",len(lams),"checked triples entries",nchecks,"max #triples/tau(D)^2 = %.3f"%maxtr)
for R in (4,6,8,11): test(R)
for R in (6,11,14): test(R,True)
