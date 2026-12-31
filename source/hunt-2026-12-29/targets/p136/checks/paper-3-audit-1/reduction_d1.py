"""Lemma 3.4 for d>=2 from the case d=1 (exact arithmetic).
By (3.5) D_jl(G) = first(j-l) * second_G(j+l), and the first factor does not depend on G.
So D_jl(G)/D_jl(G') must take one value on each of three transversals of the 3x3 matrix, for all G, G',
also for the degenerate G' = xi (x) xi, where D_jl is the number D_jl of the one-dimensional
configuration xi.n_j, xi.m_l.  The partial sums over the transversals must vanish for G and for G'."""
import random, itertools
from fractions import Fraction as Fr
random.seed(5)
def rnd(k=9): return Fr(random.randint(-k,k), random.randint(1,5))
def D(G,n,m):
    d=len(G); R=[[None]*3 for _ in range(3)]
    for j in range(3):
        a,b=[i for i in range(3) if i!=j]
        for l in range(3):
            x=[n[a][i]-m[l][i] for i in range(d)]; y=[n[b][i]-m[l][i] for i in range(d)]
            R[j][l]=sum(G[i][k]*x[i]*y[k] for i in range(d) for k in range(d))
    return R
perms=list(itertools.permutations(range(3)))
even=[p for p in perms if p in ((0,1,2),(1,2,0),(2,0,1))]; odd=[p for p in perms if p not in even]
ok=0; skipped=0; both=0
for d in (2,3,4):
    c=0
    while c<400:
        n=[[rnd() for _ in range(d)] for _ in range(2)]; n.append([-n[0][i]-n[1][i] for i in range(d)])
        a,b=random.randint(-7,7),random.randint(-7,7); N=a*a-a*b+b*b
        if N==0: continue
        c0,c1=Fr(a*a-b*b,N),Fr(2*a*b-b*b,N)
        if random.random()<.5: m=[[c0*n[l][i]+c1*n[(l+1)%3][i] for i in range(d)] for l in range(3)]
        else: m=[[c0*n[(-l)%3][i]+c1*n[(-l+1)%3][i] for i in range(d)] for l in range(3)]
        t=[rnd() for _ in range(d)]
        n=[[x+y for x,y in zip(v,t)] for v in n]; m=[[x+y for x,y in zip(v,t)] for v in m]
        G=[[Fr(0)]*d for _ in range(d)]
        for i in range(d):
            for j in range(i,d): G[i][j]=G[j][i]=rnd(20)
        xi=[rnd(20) for _ in range(d)]
        Gx=[[xi[i]*xi[j] for j in range(d)] for i in range(d)]
        A=D(G,n,m); B=D(Gx,n,m)
        n1=[sum(x*y for x,y in zip(xi,v)) for v in n]; m1=[sum(x*y for x,y in zip(xi,v)) for v in m]
        for j in range(3):
            p,q=[i for i in range(3) if i!=j]
            for l in range(3): assert B[j][l]==(n1[p]-m1[l])*(n1[q]-m1[l])
        if any(A[j][l]==0 or B[j][l]==0 for j in range(3) for l in range(3)): skipped+=1; continue
        good=0
        for fam in (even,odd):
            if all(len({A[j][p[j]]/B[j][p[j]] for j in range(3)})==1 for p in fam):
                assert all(sum(1/A[j][p[j]] for j in range(3))==0 and sum(1/B[j][p[j]] for j in range(3))==0 for p in fam)
                good+=1
        assert good>=1
        ok+=1; c+=1; both+=(good==2)
print('configurations:',ok,'(d=2,3,4), skipped (a zero D):',skipped,'; ratio constant on three transversals and all partial sums 0 in every case; both families:',both)
