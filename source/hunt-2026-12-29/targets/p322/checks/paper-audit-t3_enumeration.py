import os
# exact enumeration over all 2^n words: Lemma 11 (a),(b), product bound (6.2), Lemma 14, Lemma 6
import numpy as np, math, itertools, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from importlib import util
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'paper-audit-t2_stationary.py')).read().split("for la,E,b in")[0]
exec(src)
def run(la,a,b,n):
    h_a,_=h_of(la,a); h_b,_=h_of(la,b)
    words=np.array(list(itertools.product((la,-la),repeat=n)))
    W=len(words); ta=np.zeros(W); tb=np.zeros(W)
    mmax=np.zeros(W); Dmax=np.zeros(W); Dn=[np.zeros(W)]
    for j in range(n):
        v=words[:,j]
        ta=Fv(v,a,ta); tb=Fv(v,b,tb)
        m=h_a(ta)-h_a(tb); D=ta-tb
        mmax=np.maximum(mmax,m); Dmax=np.maximum(Dmax,D); Dn.append(D.copy())
    x=np.linspace(0,pi,2001)
    om=np.max(np.abs(h_a(x)-h_b(x)))
    g=np.linspace(0,pi,20001); t=b-a
    kap=max(np.max(h_a(g+t)-h_a(g)),np.max(h_b(g+t)-h_b(g)))
    Na=1-np.mean(0.5*sum(h_a(Fv(v,a,x)) for v in (la,-la))-h_a(x)); Nb=1-np.mean(0.5*sum(h_b(Fv(v,b,x)) for v in (la,-la))-h_b(x))
    dN=Nb-Na
    # eigenvalue counts in [a,b]
    X=np.zeros(W,int)
    for i in range(0,W,4096):
        w=words[i:i+4096]; H=np.zeros((len(w),n,n)); idx=np.arange(n); H[:,idx,idx]=w
        H[:,idx[:-1],idx[1:]]=1; H[:,idx[1:],idx[:-1]]=1
        ev=np.linalg.eigvalsh(H); X[i:i+4096]=np.sum((ev>=a)&(ev<=b),axis=1)
    P2=np.mean(X>=2); Pm=np.mean(mmax>=0.5-1e-12); PD=np.mean(Dmax>=0.25)
    # sharper version of (6.2): sum_j P(tau=j)P(Delta_{n-j}>=1/4)
    eta=n*dN+2*om+kap
    out=f"la={la} [{a},{b}] n={n}: dN={dN:.5f} om={om:.4f} kap={kap:.4f} | L11a: P(max m>=1/2)={Pm:.5f} <= {2*(n*dN+om):.5f} | L11b k=1: {P2:.5f} <= {eta:.4f}, k=2: {np.mean(X>=3):.5f} <= {eta**2:.4f} | (6.2): P(X>=2)={P2:.6f} <= P(maxD>=1/4)^2={PD**2:.6f}"
    ok = Pm<=2*(n*dN+om)+1e-6 and P2<=eta+1e-6 and np.mean(X>=3)<=eta**2+1e-6 and P2<=PD**2+1e-12
    # Lemma 6(i) consequence: X>=2 => Dn>=pi
    ok2=np.all(Dn[-1][X>=2]>=pi-1e-9)
    print(out,"| ok",ok,ok2)
for la,a,b,n in [(0.25,0.3,0.4,14),(0.25,-0.05,0.0,14),(0.25,1.7,1.8,14),(0.25,2.0,2.1,14),(0.7,0.2,0.25,14),(0.7,2.3,2.5,14),(0.7,2.6,2.65,14),(1.5,2.9,3.1,14),(1.5,0.4,0.41,14),(0.1,1.0,1.05,14)]:
    run(la,a,b,n)
# Lemma 14, exact
from numpy.linalg import eigvalsh
for la,a,n in [(0.25,1.9,12),(0.7,2.2,12),(1.5,2.5,12),(0.25,2.1,12)]:
    words=np.array(list(itertools.product((la,-la),repeat=n))); W=len(words)
    H=np.zeros((W,n,n)); idx=np.arange(n); H[:,idx,idx]=words; H[:,idx[:-1],idx[1:]]=1; H[:,idx[1:],idx[:-1]]=1
    ev=np.linalg.eigvalsh(H); X=np.sum(ev>=a,axis=1)
    h,_=h_of(la,a); x=np.linspace(0,pi,2001); D=np.mean(0.5*sum(h(Fv(v,a,x)) for v in (la,-la))-h(x))
    p2,p1=np.mean(X>=2),np.mean(X>=1)
    print(f"Lemma 14 la={la} a={a} n={n}: P(X>=2)={p2:.6f} <= P(X>=1)^2={p1**2:.6f} ; P(X>=1)={p1:.5f} <= (n+1)(1-N)={(n+1)*D:.5f}", p2<=p1**2 and p1<=(n+1)*D+1e-9)
