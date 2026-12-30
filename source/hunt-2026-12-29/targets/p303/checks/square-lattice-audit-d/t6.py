"""levels of real critical points along random paths: which neighbouring letters exchange?"""
import numpy as np, sys
from walk import *
from t3 import expH
from collections import Counter
from multiprocessing import Pool
def reals(C):
    cr=crit(C)
    if any(c[1] is None for c in cr): return None
    R=[(np.angle(w)%(2*np.pi),X/abs(X),Y/abs(Y),'s' if h.real<0 else 'e') for w,X,Y,real,h in cr if real]
    return sorted(R,key=lambda r:r[0])
def match(R1,R2):
    """identify points of R1 with R2 by position; None if not clean"""
    if len(R1)!=len(R2): return None
    m=[]
    for a in R1:
        d=[abs(a[1]-b[1])+abs(a[2]-b[2])+abs(np.exp(1j*a[0])-np.exp(1j*b[0]))+(0 if a[3]==b[3] else 5) for b in R2]
        j=int(np.argmin(d)); 
        if d[j]>0.35: return None
        m.append(j)
    return m if len(set(m))==len(m) else None
def run(seed):
    rng=np.random.default_rng(10**6+seed); C0=norm1(haar(rng)); A=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)); H=(A+A.conj().T)/2; H-=np.trace(H)/4*np.eye(4)
    out=[]; dt=0.01; prev=reals(C0); lost=0
    for k in range(1,150):
        cur=reals(C0@expH(H,k*dt))
        if cur is None or prev is None: prev=cur; continue
        m=match(prev,cur)
        if m is None: lost+=1; prev=cur; continue
        n=len(prev)
        # cyclic adjacency: neighbours i,i+1 in prev whose order is reversed in cur
        for i in range(n):
            j=(i+1)%n
            if n>2 and (m[j]+1)%n==m[i]:
                L=''.join(r[3] for r in prev); pair=prev[i][3]+prev[j][3]
                ps=parse(L); ty={p[i] for p in ps}
                out.append((pair,tuple(sorted(ty)),L))
        prev=cur
    return out,lost
if __name__=='__main__':
    with Pool(8) as p: R=p.map(run,range(int(sys.argv[1])),chunksize=4)
    c=Counter(); 
    for r,l in R:
        for pair,ty,L in r: c[(pair,ty)]+=1
    print('lost steps',sum(l for r,l in R),'exchanges',sum(c.values()))
    for k,v in c.most_common(): print(k,v)
