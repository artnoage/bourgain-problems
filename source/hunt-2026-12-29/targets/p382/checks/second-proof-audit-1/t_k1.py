import numpy as np
from t_gap import *
rng=np.random.default_rng(3)
def nrm(P,Pi,z,n,its=150):
    f=rng.normal(size=n)+1j*rng.normal(size=n); f-=f.mean(); f/=np.linalg.norm(f)
    for _ in range(its):
        h=sum(zz*f[p] for zz,p in zip(z,P)); f=sum(np.conj(zz)*h[p] for zz,p in zip(z,Pi)); f-=f.mean(); r=np.linalg.norm(f); f/=r
    return np.sqrt(r)/len(P)
for q in (5,7,11,13,25):
    E,key=group(q); n=len(E); w1=0; w2=0; sizes=set(); exc=[]
    for a in range(4):
        for j in range(4):
            V=Vset(a,j); sizes.add(len(V)); P=[leftperm(E,key,v,q) for v in V]; Pi=[leftperm(E,key,inv(v),q) for v in V]
            S=[leftperm(E,key,mul(v2,inv(v1)),q) for v1 in V for v2 in V if v1!=v2]
            o=orbit_size(S,n)
            if o<n: exc.append((a,j,o)); continue
            w1=max(w1,nrm(P,Pi,np.ones(len(V)),n))
            for _ in range(3): w2=max(w2,nrm(P,Pi,np.exp(2j*np.pi*rng.random(len(V))),n,60))
    print(q,n,"sizes",sizes,"kappa=1: %.4f  random phases: %.4f"%(w1,w2),"exceptional",exc,flush=True)
