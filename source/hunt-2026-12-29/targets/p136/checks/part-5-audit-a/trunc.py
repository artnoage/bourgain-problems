# Truncation, all sextuples (no sampling): coefficient of resonant sextuples without common index with inner index l restricted to |l|<=N.  d=2, N=5,6; d=1, N=30; d=3, N=2.  Exact (G with rational entries that behaves like (DC) on the box: all divisors non-zero is asserted).
from fractions import Fraction as F
import itertools
from collections import defaultdict
def run(d,N):
    B=[x for x in itertools.product(range(-N,N+1),repeat=d) if sum(t*t for t in x)<=N*N]
    G=[[F(1000003 if i==j else 0)+F(7919*(i+1)*(j+1)+104729*(i+j)) for j in range(d)] for i in range(d)]
    b=lambda u,w: sum(G[i][j]*u[i]*w[j] for i in range(d) for j in range(d))
    D=defaultdict(list)
    for t in itertools.combinations_with_replacement(B,3):
        D[tuple(sum(x[i] for x in t) for i in range(d))+tuple(sum(x[i]*x[j] for x in t) for i in range(d) for j in range(i,d))].append(t)
    tot=nz=0; m1=m2=9; small=0
    for v in D.values():
        for n,m in itertools.combinations(v,2):
            if set(n)&set(m): continue
            tot+=1; full=F(0); tr=F(0); mods=sorted((sum(t*t for t in x)**.5 for x in n+m),reverse=True)
            for k in range(3):
                for c in range(3):
                    i,j=[r for r in range(3) if r!=c]
                    u=tuple(n[i][r]-m[k][r] for r in range(d)); w=tuple(n[j][r]-m[k][r] for r in range(d)); q=b(u,w); assert q!=0
                    l=tuple(n[i][r]+n[j][r]-m[k][r] for r in range(d)); full+=1/q
                    if sum(t*t for t in l)<=N*N: tr+=1/q
            assert full==0
            if 3*mods[0]<=N: small+=1; assert tr==0
            if tr!=0: nz+=1; m1=min(m1,mods[0]/N); m2=min(m2,mods[1]/N)
    print('d',d,'N',N,'resonant sextuples without common index:',tot,'; full coefficient 0 for all; truncated coefficient non-zero:',nz,'; min |p1|/N = %.3f, min |p2|/N = %.3f among these (claims: >1/3, >1/15); sextuples with 3x<=N (truncated coefficient 0): %d'%(m1,m2,small))
run(1,30); run(1,45); run(2,5); run(2,6); run(3,2)
