"""the starts of walkD.py for which 3000 steps were not enough: longer random walks with other random numbers.  auditor's code"""
from walkD import *
def run2(a):
    seed,trial=a; rng=np.random.default_rng(777000+seed)
    while True:
        C=norm1(haar(rng)); R=reals(C)
        if R is not None and len(R)>=8 and len(R)%2==0: break
    rng=np.random.default_rng(10**6*trial+seed); r0=len(R); st=0.03; n=0; rej=0
    while n<12000:
        n+=1
        A=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)); H=(A+A.conj().T)/2; H-=np.trace(H)/4*np.eye(4); H/=np.linalg.norm(H)/4
        s=st*10**rng.uniform(-1,1); C1=C@expH(H,s); R1=reals(C1)
        if R1 is None: continue
        if len(R1)==len(R):
            m=match(R,R1)
            if m is not None and same_order(R,R1,m): C,R=C1,R1; st=min(st*1.1,.08)
            else: rej+=1; st=max(st*.9,1e-4)
        elif abs(len(R1)-len(R))==2 and (fold_event(R,R1) or fold_event(R1,R)):
            b=bis(C,H,R,R1,s)
            if b is not None and b[0][0]<1e-2 and set(b[0][1])=={'s','e'} and b[1]>1e-5: return seed,trial,r0,n,rej,b
            rej+=1; st=max(st*.9,1e-4)
        else: rej+=1; st=max(st*.9,1e-4)
    return seed,trial,r0,None,rej,''.join(x[3] for x in R)
if __name__=='__main__':
    with Pool(7) as p:
        for x in p.imap_unordered(run2,[(s,t) for t in (1,2) for s in (13,16,95,113,167,202,203)]): print(x); sys.stdout.flush()
