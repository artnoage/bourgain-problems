# exact integer checks of 40.6 and of the second derivation of the decoupling
import random
from fractions import Fraction as Fr
random.seed(1)
def q(t):
    d={}
    for a in (0,4,7,11): d[t+a]=1
    for b in (1,2,9,10): d[t+b]=-1
    return d
def S(g,n): return sum(v for k,v in g.items() if k>=n)
def add(*gs):
    r={}
    for c,g in gs:
        for k,v in g.items(): r[k]=r.get(k,0)+c*v
    return r
# PTE identities
for r in range(4): assert sum(n**r*v for n,v in q(5).items())==0
for nu in (0,1,2,3):
    for m in (1,2,3):
        Np=2**nu-1; L=24*Np
        cells=[2**nu*(2*j+1)-1 for j in range(m+2)]
        J={};D=[];Y=[]
        for j,c in enumerate(cells):
            rj=Fr(1,2**j)
            Dc={k:2*v for k,v in q(24*c+1).items()}; Yc={k:2*v for k,v in q(24*c+13).items()}
            if j<=m: D.append(Dc)
            Y.append(Yc)
            for n in (list(Dc) if j<=m else [])+list(Yc): J[n]=(12 if n-24*c in (5,8,17,20) else 6)*rj
        J[24*cells[m]+4]=Fr(1,2**m)
        assert min(J)>L
        top=max(J)
        P=[Fr(random.randint(-9,9),30) for _ in range(2*m+3)]
        DeltaP=add(*[(p,v) for p,v in zip(P,D+Y)])
        gE=add((1,J),(1,DeltaP))
        low={n:Fr(random.randint(0,9),7) for n in range(1,L+1)}
        g=add((1,low),(1,gE))
        H=lambda g,top=top: sum(n*n*v for n,v in g.items())-sum(S(g,n)**2 for n in range(1,top+1))
        M=sum(gE.values()); assert M==sum(J.values())
        p=sum(n*v for n,v in low.items())
        # H(low+E) = H(low) - 2 M p - L M^2 + sum_E n^2 g - sum_{n>L} S_n(gE)^2
        rhs=H(low)-2*M*p-L*M*M+sum(n*n*v for n,v in gE.items())-sum(S(gE,n)**2 for n in range(L+1,top+1))
        assert H(g)==rhs
        # H_E(J+Delta P)-H_E(J) = -24 |P|^2
        HE=lambda g: sum(n*n*v for n,v in g.items())-sum(S(g,n)**2 for n in range(L+1,top+1))
        assert HE(gE)-HE(J)==-24*sum(x*x for x in P)
        # single action used in 40.6 and the Lax eigenvalue: n=24c0+13, n+1=24c0+14
        n=24*cells[0]+13
        assert DeltaP[n]==2*P[m+1] and J[n]==6
        assert S(DeltaP,n+1)==-2*P[m+1]
print("exact checks passed: decoupling formula, -24|P|^2, modes used in 40.6")
import math
r=math.sqrt(6/11)
print("limit of the change/kappa",r,"; 0.1*gamma_n(u_0)/kappa -> 0.6 ; bound used 0.68 > 0.61")
print("31+204(2s+3) =", 31+204*3,"+",204*2,"s")
