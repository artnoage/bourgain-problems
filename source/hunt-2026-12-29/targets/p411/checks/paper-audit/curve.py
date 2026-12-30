# Sanity check of Prop 4.1: largest dN-measure p(eps) of X(E,mu,beta,eps) over mu in [-1,1], beta
import numpy as np
from scipy.linalg import eigvalsh_tridiagonal
om=(np.sqrt(5)-1)/2
def spec(lam,K,ths):
    return np.sort(np.concatenate([eigvalsh_tridiagonal(2*lam*np.cos(2*np.pi*(th+om*np.arange(K))),np.ones(K-1)) for th in ths]))
def maxfrac(l1,l2,E,epss,K=4000):
    e1=spec(l1,K,(0.123,0.377,0.7771)); e2=e1 if l1==l2 else spec(l2,K,(0.123,0.377,0.7771))
    n=len(e1)
    a=(np.arange(n)+0.5)/n
    y=E-e1
    idx=np.searchsorted(e2,y)
    b=idx/n
    lo=np.where(idx>0,np.abs(y-e2[np.clip(idx-1,0,n-1)]),9); hi=np.where(idx<n,np.abs(e2[np.clip(idx,0,n-1)]-y),9)
    d=np.minimum(lo,hi)
    out=[]
    for eps in epss:
        s=d<=eps
        A=a[s];B=b[s]
        best=0;bmu=float("nan")
        for mu in np.linspace(-1,1,int(min(801,4/eps))+1):
            c=np.sort(B-mu*A)
            j=np.searchsorted(c,c+2*eps,side='right')
            m=(j-np.arange(len(c))).max() if len(c) else 0
            if m>best: best=m;bmu=mu
        out.append((eps,round(best/n,4),round(bmu,3)))
    return out
eps=[0.1,0.05,0.02,0.01,0.005,0.0025]
for (l1,l2,E) in ((1.5,1.5,0.0),(1.5,1.5,0.05),(1.5,1.5,0.3),(1.5,1.5,1.7),(1.5,1.2,0.0),(1.5,1.2,0.4)):
    print(l1,l2,E,maxfrac(l1,l2,E,eps))
