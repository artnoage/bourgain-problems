# maximise over the past (E_i, psi_i(y-4), psi_i(y-3)) the conditional probability p(kappa) that |S^0(x)|<=kappa at the six sites y-3..y+2
import numpy as np, sys
from step2_prob import prob, example
from multiprocessing import Pool
def norm(x,m,W,sep):
    E=np.clip(x[:m],-3,W+3); a=x[m:2*m].copy(); b=x[2*m:3*m].copy()
    r=np.sqrt(a[0]**2+b[0]**2); a/=r; b/=r
    a=np.clip(a,-3,3); b=np.clip(b,-3,3)
    s=np.sort(E); return E,a,b,(np.diff(s).min()>=sep)
def job(arg):
    seed,W,l,sep=arg; rng=np.random.default_rng(seed); m=len(l); res=[]
    # start: random, or the Remark example perturbed
    if seed%3==0 and m==4:
        v=rng.uniform(0,W,2); _,E,a,b=example(W,v[0],v[1]); x=np.concatenate([E,a,b]); 
        # normalise l order (1,1,-1,-1)
    else: x=np.concatenate([rng.uniform(-3,W+3,m),rng.normal(size=2*m)])
    best=-1
    for kap in [0.3,0.1,0.03,0.01,0.003,0.001]:
        best=-1; sig=0.3
        for it in range(500):
            y=x+ (rng.normal(size=3*m)*sig*10**(-3*rng.random()) if it>0 else 0)
            E,a,b,ok=norm(y,m,W,sep)
            if not ok: continue
            p,_=prob(l,E,a,b,kap,W,1500,rng)
            if p>best: best=p; x=np.concatenate([E,a,b])
        E,a,b,ok=norm(x,m,W,sep)
        p,_=prob(l,E,a,b,kap,W,60000,rng); res.append(p)
    return res,x
if __name__=='__main__':
    for (W,l) in [(1.0,[1,1,-1,-1]),(4.0,[1,1,-1,-1]),(1.0,[2,-1,-1]),(4.0,[2,-1,-1])]:
        with Pool(8) as pool: out=pool.map(job,[(s,W,l,0.5) for s in range(48)])
        R=np.array([o[0] for o in out]); mx=R.max(0); ks=np.array([0.3,0.1,0.03,0.01,0.003,0.001])
        print('W=%g l=%s: sup found of p(kappa):'%(W,l),', '.join('%.0e: %.2e'%(k,p) for k,p in zip(ks,mx)),' p/kappa^(1/5):',', '.join('%.1e'%(p/k**.2) for k,p in zip(ks,mx)),flush=True)
        j=R[:,-1].argmax(); print('   best past at kappa=1e-3:',np.round(out[j][1],3))
