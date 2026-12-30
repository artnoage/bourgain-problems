"""Empirical test of Theorem D: random walk inside one component of G (steps that exchange levels or meet a Dirac point are rejected);
a component 'has a fold face' if a step changes r by +-2 with all other letters matched and in the same cyclic order, confirmed by bisection."""
import numpy as np, sys
from walk import *
from t3 import expH
from t6 import reals, match
from collections import Counter
from multiprocessing import Pool
def same_order(R1,R2,m):
    n=len(R1); return all(m[(i+1)%n]==(m[i]+1)%n for i in range(n))
def dist(a,b): return abs(a[1]-b[1])+abs(a[2]-b[2])+abs(np.exp(1j*a[0])-np.exp(1j*b[0]))+(0 if a[3]==b[3] else 5)
def fold_event(R1,R2):
    """R2 has two letters less than R1: remove an adjacent s,e pair of R1 which are close to each other"""
    if len(R1)-len(R2)!=2: return False
    n=len(R1); best=None
    for i in range(n):
        j=(i+1)%n
        if {R1[i][3],R1[j][3]}!={'s','e'}: continue
        d=abs(R1[i][1]-R1[j][1])+abs(R1[i][2]-R1[j][2])
        if best is None or d<best[0]: best=(d,i,j)
    if best is None: return False
    R=[R1[k] for k in range(n) if k not in best[1:]]
    m=match(R,R2)
    return m is not None and same_order(R,R2,m)
def bis(C,H,R0,R1,t):
    """bisection to the fold: returns distance of the merging pair at the end"""
    lo,hi=0,t
    for _ in range(30):
        mid=(lo+hi)/2; R=reals(C@expH(H,mid))
        if R is None: return None
        if len(R)==len(R0): lo=mid
        else: hi=mid
    C1=C@expH(H,lo if len(R0)>len(R1) else hi); R=reals(C1)
    n=len(R); d=min((abs(R[i][1]-R[(i+1)%n][1])+abs(R[i][2]-R[(i+1)%n][2]),R[i][3]+R[(i+1)%n][3]) for i in range(n))
    # other levels distinct?
    g=sorted((R[(i+1)%n][0]-R[i][0])%(2*np.pi) for i in range(n))
    return d,g[1]
def run(seed):
    rng=np.random.default_rng(777000+seed)
    while True:
        C=norm1(haar(rng)); R=reals(C)
        if R is not None and len(R)>=8 and len(R)%2==0: break
    r0=len(R); st=0.03; n=0; rej=0
    while n<3000:
        n+=1
        A=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)); H=(A+A.conj().T)/2; H-=np.trace(H)/4*np.eye(4)
        C1=C@expH(H,st); R1=reals(C1)
        if R1 is None: continue
        if len(R1)==len(R):
            m=match(R,R1)
            if m is not None and same_order(R,R1,m): C,R=C1,R1; st=min(st*1.1,.06)
            else: rej+=1; st=max(st*.8,1e-4)
        elif abs(len(R1)-len(R))==2 and (fold_event(R,R1) or fold_event(R1,R)):
            b=bis(C,H,R,R1,st)
            if b is not None and b[0][0]<1e-2 and set(b[0][1])=={'s','e'} and b[1]>1e-5: return seed,r0,n,rej,b
            rej+=1; st=max(st*.8,1e-4)
        else: rej+=1; st=max(st*.8,1e-4)
    return seed,r0,None,rej,None
if __name__=='__main__':
    with Pool(8) as p: Rr=p.map(run,range(int(sys.argv[1])),chunksize=2)
    by={}
    for s,r0,n,rej,b in Rr: by.setdefault(r0,[]).append(n)
    for r0 in sorted(by): v=by[r0]; print('r =',r0,'starts',len(v),'fold found',sum(x is not None for x in v),'steps median/max',np.median([x for x in v if x]),max([x for x in v if x] or [0]))
    print([x for x in Rr if x[2] is None])
