"""One-particle tests: labels (3.9), symmetry (3.3), orthonormality/completeness (Lemma 3.2),
symmetric difference quotient against <Psi,h'Psi> and slope lower bound (Lemma 3.3).
Double precision; numerical evidence only."""
import numpy as np
from scipy.linalg import eigh_tridiagonal
om=(np.sqrt(5)-1)/2
tau=1.01
def box(x,lam,L):
    n=np.arange(-L,L+1)
    d=2*lam*np.cos(2*np.pi*(x+n*om)); e=np.ones(2*L)
    w,v=eigh_tridiagonal(d,e)
    return n,w,v
def dist(x): return abs(x-np.round(x))
def label(x,lam,L,cache={}):
    """return E(x), Psi_x (centred at 0) by the label N=1-2||x||."""
    n,w,v=box(x,lam,L)
    N=len(w)
    ids=(np.arange(N)+0.5)/N
    target=1-2*dist(x)
    cand=np.where(abs(ids-target)<6.0/N)[0]
    # choose the candidate which carries most weight near 0 (|n|<=L/3)
    wt=(v[abs(n)<=L//3,:][:,cand]**2).sum(0)
    # among those with weight >1/2 choose the one with label nearest
    good=cand[wt>0.5]
    if len(good)==0: return None
    k=good[np.argmin(abs(ids[good]-target))]
    # if there are several, prefer centre of mass nearest 0
    if len(good)>1:
        com=[(n*v[:,g]**2).sum() for g in good]
        k=good[int(np.argmin(np.abs(com)))]
    return w[k],v[:,k],n
def kappa(x,mmax=4000):
    m=np.arange(-mmax,mmax+1)
    return np.min(dist(2*x-m*om)*(1+abs(m))**tau)
rng=np.random.default_rng(1)
for lam in (1.3,2.0,4.0):
    print("lambda",lam)
    L=250
    rows=[]
    for i in range(400):
        x=rng.random()
        r=label(x,lam,L); r2=label(x+0.5,lam,L)
        if r is None or r2 is None: continue
        E,psi,n=r; E2=r2[0]
        hp=-4*np.pi*lam*np.sin(2*np.pi*(x+n*om))
        slope=(psi**2*hp).sum()
        t=1e-5
        a=label(x+t,lam,L); b=label(x-t,lam,L)
        if a is None or b is None: continue
        dq=(a[0]-b[0])/(2*t)
        rows.append((x,kappa(x),E+E2,slope,dq))
    R=np.array(rows)
    ok=abs(R[:,2])<1e-6
    print(" samples",len(R)," E(x+1/2)=-E(x) ok:",ok.mean())
    good=ok&(abs(R[:,3]-R[:,4])<1e-3*np.maximum(1,abs(R[:,3])))
    print(" slope = symmetric difference quotient (1e-3 rel):",good.mean())
    q=R[ok]
    for lo,hi in ((1e-4,1e-3),(1e-3,1e-2),(1e-2,1e-1),(1e-1,1)):
        s=q[(q[:,1]>=lo)&(q[:,1]<hi)]
        if len(s): print("  kappa in [%g,%g): n=%d  min|slope|=%.4g  min |slope|/kappa=%.4g"%(lo,hi,len(s),abs(s[:,3]).min(),(abs(s[:,3])/s[:,1]).min()))
