# Tests for Section 6.3/7: slicing lemma, derivative lower bound of Lemma 7.2(b), and the one-index probability (Monte Carlo, n=0: omega=lambda)
import numpy as np
from sec2_test import Wmat, fixpoint, dLam, rs
rng=np.random.default_rng(3)
# (1) slicing lemma for random linear + mildly nonlinear f
worst=0
for t in range(300):
    n=rng.integers(1,5); l=10**rng.uniform(-2,0,n); d=rng.choice([-1,0,1],n)
    if not d.any(): continue
    a=rng.normal(size=n)
    beta=(a*d).sum()
    if beta<=0.05: continue
    v=rng.uniform(-1,1,(200000,n))*l
    f=v@a
    c=np.median(f)+rng.normal()*f.std()*0.3; u=10**rng.uniform(-3,-0.5)*f.std()
    p=(np.abs(f-c)<=u).mean(); bd=sum(u/(l[i]*beta) for i in range(n) if d[i])
    worst=max(worst,(p-3*np.sqrt(p/200000))/bd)
print("slicing: max P/bound = %.3f (<=1)"%worst)
# (2) derivative of k'.lambda in the direction d=sgn on the low part
Lm=160
bad=1e9
for t in range(400):
    v=np.zeros(Lm+1,dtype=complex); v[1:]=rng.uniform(-1,1,Lm)*rs/np.arange(1,Lm+1)**1.5/2.7
    J0=rng.integers(1,9)              # low modes 1..J0
    S=rng.choice(np.arange(1,J0+1),size=rng.integers(1,J0+1),replace=False)
    k={int(i):int(rng.choice([-1,1])*rng.integers(1,6)) for i in S}
    for _ in range(rng.integers(0,3)):
        b=int(rng.integers(J0+1,J0+12)); k[b]=k.get(b,0)+int(rng.choice([-1,1]))
    W=Wmat(v,Lm); der=0; lo=hi=0
    for j,kj in k.items():
        if kj==0: continue
        Lam,eta=fixpoint(W,j); g=dLam(eta).real; lam=np.sqrt(Lam.real)
        der+=kj*sum(np.sign(k[i])*g[i] for i in S)/(2*lam)
        if j<=J0: lo+=abs(kj)/lam
        else: hi+=abs(kj)/lam
    lb=7/16*lo-hi/16; i0=min(S)
    assert der>=lb and lb>=5/16/np.sqrt(fixpoint(W,int(max(S)))[0].real)-1e-12
    bad=min(bad,der/lb)
print("Lemma 7.2(b): min (derivative)/(lower bound) = %.3f (>=1)"%bad)
