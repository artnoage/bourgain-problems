import numpy as np, sys
from walk import *
from collections import Counter
from multiprocessing import Pool
def expH(H,t):
    l,U=np.linalg.eigh(H); return (U*np.exp(1j*t*l))@U.conj().T
def pts(C):
    cr=crit(C)
    if any(c[1] is None for c in cr): return None
    return cr
def dist(a,b): return abs(np.log(a[0]/b[0]))+abs(np.log(a[1]/b[1]))+abs(np.log(a[2]/b[2])) if True else 0
def wrapd(a,b):
    s=0
    for i in range(3):
        v=np.log(a[i]/b[i]); s+=abs(v)
    return s
def run(seed):
    rng=np.random.default_rng(seed); C0=norm1(haar(rng)); A=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)); H=(A+A.conj().T)/2; H-=np.trace(H)/4*np.eye(4)
    res=[]; dt=0.01; prev=pts(C0)
    if prev is None: return res
    t=0
    for k in range(1,120):
        t1=k*dt; cur=pts(C0@expH(H,t1))
        if cur is None: prev=None; continue
        if prev is None: prev=cur; continue
        for p in prev:
            if p[3] or abs(np.log(abs(p[0])))>0.15: continue
            q=min(cur,key=lambda c: wrapd(c,p))
            if q[3] or wrapd(q,p)>0.5: continue
            a=np.log(abs(p[0])); b=np.log(abs(q[0]))
            if a<0<b:           # inside -> outside (partner goes the other way)
                lo,hi=t1-dt,t1; pl=p
                for _ in range(40):
                    mid=(lo+hi)/2; cm=pts(C0@expH(H,mid))
                    if cm is None: break
                    qm=min(cm,key=lambda c: wrapd(c,pl))
                    if np.log(abs(qm[0]))<0: lo=mid; pl=qm
                    else: hi=mid
                cm=pts(C0@expH(H,lo)); 
                if cm is None: continue
                qm=min(cm,key=lambda c: wrapd(c,pl))
                if qm[3]: continue
                W=word(cm); L=''.join(l for _,l in W); ps=parse(L); th=np.angle(qm[0])%(2*np.pi); n=len(W)
                k0=sum(a<th for a,_ in W)-1
                # distance to nearest real level, phase length
                types={pp[k0%n][0] if pp[k0%n][0] in 'NG' else pp[k0%n] for pp in ps}
                partner=min((c for c in cm if not c[3] and wrapd(c,qm)>1e-9),key=lambda c: abs(c[0]-1/np.conj(qm[0])))
                gap=min(abs((th-a+np.pi)%(2*np.pi)-np.pi) for a,_ in W)
                res.append((seed,lo,L,types,float(np.log(abs(qm[0]))),abs(partner[0]-qm[0]),abs(np.log(abs(qm[1]*qm[0]**.5))),gap,len(ps)))
        prev=cur
    return res
if __name__=='__main__':
    n0=int(sys.argv[1]); n1=int(sys.argv[2])
    with Pool(8) as p: R=p.map(run,range(n0,n1),chunksize=4)
    R=[x for r in R for x in r]
    c=Counter()
    for x in R: c[tuple(sorted(x[3]))]+=1
    print('crossings',len(R),c)
    print(Counter(len(x[2]) for x in R))
    for x in sorted(R,key=lambda x:x[7])[:8]: print(x)
    for x in R:
        if not (x[3]&{'N','G'}): print('VIOLATION?',x)
