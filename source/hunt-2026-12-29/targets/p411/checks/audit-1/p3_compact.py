"""P3: (4.5): sup_{|z-x0-iY|<1/16} |s m~(z-E) + s' mu m(z)| >= c e(E)."""
import numpy as np
from p2_identities import Model
p,q=21,34
nod={l:Model(l,p,q).nodes(60) for l in (1.2,1.5,2.0)}
def m(l,z): 
    z=np.asarray(z); return np.mean(1/(z[...,None]-nod[l]),axis=-1)
th=np.arange(16)*2*np.pi/16
disc=np.concatenate([[0],np.exp(1j*th)/16,np.exp(1j*th)/32])
def scan(l1,l2,Es):
    best=[]
    for E in Es:
        mn=np.inf
        for x0 in np.linspace(-(2+2*l1),2+2*l1,33):
            for Y in (1,1.5,2):
                z=x0+1j*Y+disc
                a=m(l2,z-E); b=m(l1,z)
                # minimise over mu' in [-1,1] (sign absorbed): sup|a+mu' b|
                mus=np.linspace(-1,1,401)
                s=np.abs(a[None,:]+mus[:,None]*b[None,:]).max(axis=1)
                mn=min(mn,s.min())
        best.append(mn)
    return np.array(best)
for l in (1.2,1.5,2.0):
    Es=np.array([1e-3,1e-2,0.1,0.5,1,2,3,5,2*l+2*l+5])
    r=scan(l,l,Es)
    print("equal couplings lam=%.1f:"%l," E:",Es," min sup|Q'|:",np.array2string(r,precision=3)," ratio to min(1,|E|):",np.array2string(r/np.minimum(1,Es),precision=3))
for l1,l2 in ((1.5,2.0),(1.2,2.0),(1.2,1.5)):
    Es=np.array([0,1e-3,1e-2,0.1,0.5,1,2,5,10])
    print("different couplings",l1,l2," min sup|Q'|:",["%.2e"%t for t in scan(l1,l2,Es)])
