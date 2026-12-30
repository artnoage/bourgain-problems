# numerical sanity check of the norm equivalence used in the second derivation:
# ||h||_{B_T}  ~  ||h||_{X_N} + sum_{j<N} T^{(N-j-1/2)/2} |h^{(j)}(0)|
import numpy as np
from numpy.polynomial import polynomial as P
rng=np.random.default_rng(1)
N=8
g=np.concatenate([[0],np.logspace(-10,np.log10(9.0),9000)])
k=np.concatenate([-g[:0:-1],g]); wt=np.gradient(k)
def derivs(c,a):
    # p(k) exp(-a k^2)
    out=[c]
    for _ in range(N):
        d=P.polyadd(P.polyder(out[-1]) if len(out[-1])>1 else np.zeros(1), P.polymul([0,-2*a],out[-1])); out.append(d)
    return out
def L2(v): return np.sqrt(np.sum(wt*np.abs(v)**2))
res=[]
for trial in range(300):
    deg=rng.integers(0,13); a=10**rng.uniform(-0.3,1.5)
    c=np.zeros(14); 
    if trial%3==0: c[:deg+1]=rng.normal(size=deg+1)
    elif trial%3==1: c[deg]=1.0
    else: c[:deg+1]=rng.normal(size=deg+1)*10.0**rng.uniform(-6,0,size=deg+1)
    ds=derivs(c,a); e=np.exp(-a*k**2)
    v=[P.polyval(k,d)*e for d in ds]
    xn=sum(L2(np.abs(k)**i*v[b]) for b in range(N+1) for i in range(N+1-b))
    r=[]
    for T in [1e4,1e6,1e8,1e10,1e12]:
        om=np.sqrt(k**2+1/T)/(1+k**2)
        bt=sum(L2(om**(-(N-b))*v[b]) for b in range(N+1))
        rhs=xn+sum(T**((N-j-0.5)/2)*abs(ds[j][0]) for j in range(N))
        r.append(bt/rhs)
    res.append(r)
res=np.array(res); print('min',res.min(0)); print('max',res.max(0))
