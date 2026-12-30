# past = solutions for the constant potential v (gradient of E_a+E_b-E_{n+1-a}-E_{n+1-b} vanishes there, C^0 != 0):
# conditional probability p(kappa) that |S^0|<=kappa at the six sites; and a local search started there
import numpy as np
from step2_prob import prob
from adversary import norm
from multiprocessing import Pool
ks=[0.3,0.1,0.03,0.01,0.003,0.001,1e-4,1e-5]
def past(v,k1,k2,p1,p2,rng=None):
    E=[v+2*np.cos(k1),v+2*np.cos(k2),v-2*np.cos(k1),v-2*np.cos(k2)]
    a=[np.sin(p1),np.sin(p2),np.sin(p1),np.sin(p2)]
    b=[np.sin(k1+p1),np.sin(k2+p2),-np.sin(k1+p1),-np.sin(k2+p2)]
    return E,a,b
def job(arg):
    seed,W=arg; rng=np.random.default_rng(1000+seed); l=[1,1,-1,-1]
    while True:
        E,a,b=past(rng.uniform(0,W),rng.uniform(0.1,1.5),rng.uniform(0.1,1.5),rng.uniform(0,np.pi),rng.uniform(0,np.pi))
        if np.diff(np.sort(E)).min()>=0.5: break
    x=np.concatenate([E,a,b]); r=np.hypot(a[0],b[0]); x[4:]/=r; plain=[prob(l,x[:4],x[4:8],x[8:],k,W,60000,rng)[0] for k in ks]
    res=[]
    for kap in ks:
        best=-1
        for it in range(300):
            y=x+(rng.normal(size=12)*0.1*10**(-3*rng.random()) if it>0 else 0)
            E,a,b,ok=norm(y,4,W,0.5)
            if not ok: continue
            p,_=prob(l,E,a,b,kap,W,1500,rng)
            if p>best: best=p; x=np.concatenate([E,a,b])
        E,a,b,ok=norm(x,4,W,0.5); res.append(prob(l,E,a,b,kap,W,60000,rng)[0])
    return plain,res
if __name__=='__main__':
    for W in [0.05,0.2,1.0,4.0]:
        with Pool(8) as pool: out=pool.map(job,[(s,W) for s in range(48)])
        P=np.array([o[0] for o in out]).max(0); R=np.array([o[1] for o in out]).max(0)
        print('W=%g'%W); print('  constant-potential past, max over 48:',', '.join('%.0e: %.1e'%z for z in zip(ks,P)))
        print('  after local search                  :',', '.join('%.0e: %.1e'%z for z in zip(ks,R)),flush=True)
