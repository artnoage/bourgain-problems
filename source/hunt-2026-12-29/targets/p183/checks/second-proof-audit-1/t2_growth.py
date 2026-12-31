import numpy as np, math
rng=np.random.default_rng(1)
def maxu(E,lam,n):
    P=np.array([[1.,0.,0.,1.]])
    best=[]
    for k in range(n):
        out=[]
        for x in (E-lam,E+lam):
            p,q,r,s=P.T
            out.append(np.stack([p*x+q,-p,r*x+s,-r],axis=1))
        P=np.concatenate(out)
        hs=(P**2).sum(1)
        nr2=(hs+np.sqrt(np.maximum(hs*hs-4,0)))/2
        if len(P)>4000:
            idx=np.argpartition(-nr2,3000)[:3000]
            keep=np.concatenate([idx,rng.integers(0,len(P),1000)]); P=P[keep]
        best.append(math.log(nr2.max()))
    return best
worst=-1e9
for lam in [1e-2,3e-3,1e-3,1e-4]:
    for E in [0,1,-1,math.sqrt(2),2-lam,2,2+lam,2+2*lam,-2-2*lam,0.5,lam]:
        n=int(min(500,8/ math.sqrt(lam)))
        b=maxu(E,lam,n)
        gap=max(b[k-1]-(math.log(1/lam)+14*math.sqrt(lam)*k) for k in range(1,n+1))
        worst=max(worst,gap)
        print(f"lam={lam:g} E={E:.4f} n={n} u_max={b[-1]:.3f} bound={math.log(1/lam)+14*math.sqrt(lam)*n:.3f} max(u-bound)={gap:.3f}")
print('largest value of u-bound (must be <=0):',worst)
