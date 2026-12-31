# Numerical sanity tests with random arrays (no proof): (10), (11) Hoelder step, Lemma 2.4, and the HLS step in the case d=1.
import numpy as np
rng=np.random.default_rng(1)
def heavy(n): return np.exp(rng.normal(0,rng.uniform(.1,6),n))
w10=w11=w24=0.
for _ in range(20000):
    a=rng.uniform(1.01,1.99); q=rng.uniform(1.005,a); n=rng.integers(1,40)
    X,W=heavy(n),heavy(n); m=heavy(n); m/=m.sum()
    w10=max(w10,(X.sum()**a/W.sum()**(a-q))/(m**(1-q)*X**a/W**(a-q)).sum())
    A=rng.uniform(a,2)+1e-9; T=heavy(n); V=(T**(A-a)*W**(a-q))**(1/(A-q))
    w11=max(w11,V.sum()**(A-q)/(T.sum()**(A-a)*W.sum()**(a-q)))
for _ in range(4000):
    a=rng.uniform(1.01,1.99); q=rng.uniform(1.005,a); r=int(rng.integers(2,5)); g=(q-1)/(r-1)
    nz=60; EZ=np.ones(nz); prod=np.ones(nz); Kmax=0; Ew=np.zeros(nz)
    data=[]
    for i in range(r):
        n=int(rng.integers(1,12)); meas=heavy(n)/n
        G=np.exp(rng.normal(0,2,(n,nz))); w=np.exp(rng.normal(0,2,(n,nz)))
        Z=(G**(2*a)/w**(a-q))**(1/r)
        EZ=EZ*(meas@Z); prod=prod*(meas@G**2)**(a/r); Kmax=max(Kmax,(meas@Z**r).sum()); Ew=np.maximum(Ew,meas@w)
    w24=max(w24,(prod/Ew**(a-q)).sum()/(Kmax**(1-g)*EZ.sum()**g))
print("max ratio (10):",w10," (11):",w11," Lemma 2.4:",w24,"  (all must be <= 1)")
# HLS step: sum_{i<=j} T_i T_j / V_ij^{2-q} <= C_q (sum (T_i^2/V_i^{2-q})^{1/q})^q, V_ij = sum of V_k between i and j
def hls(T,V,q):
    # V_ij >= V_i+V_j (i<j) and V_ii = V_i are used as a floor: plain differences of cumulative sums lose small V_i.
    c=np.concatenate([[0],np.cumsum(V)]); n=len(T)
    Vij=c[1:][None,:]-c[:-1][:,None]; Vij=np.maximum(Vij,V[:,None]+V[None,:]); Vij[np.arange(n),np.arange(n)]=V
    iu=np.triu_indices(n)
    return (T[iu[0]]*T[iu[1]]/Vij[iu]**(2-q)).sum()/((T**2/V**(2-q))**(1/q)).sum()**q
from math import gamma,pi
def lieb(q):      # sharp HLS constant, N=1, lambda=2-q (the constant in Frank-Lieb (1.1))
    l=2-q; return pi**(l/2)*gamma(.5-l/2)/gamma(1-l/2)*(gamma(.5)/gamma(1))**(-1+l)
for q in (1.1,1.3,1.6,1.9):
    row=[]
    for n in (10,100,1000,3000):
        b=0.
        for _ in range(200 if n<3000 else 40):
            k=rng.integers(0,4)
            if k==0: T,V=heavy(n),heavy(n)
            elif k==1: T,V=np.ones(n),np.ones(n)
            elif k==2: V=np.exp(np.linspace(0,rng.uniform(-30,30),n)); T=V*heavy(n)**.2
            else:                       # density close to the HLS extremal (1+x^2)^{-q/2}
                V=np.ones(n)*rng.uniform(.001,1); x=(np.arange(n)-n/2)*V; T=V*(1+x*x)**(-q/2)
            b=max(b,hls(T,V,q))
        row.append(round(b,3))
    print("HLS step, q=%.1f, largest ratio for n=10,100,1000,3000:"%q,[float(x) for x in row],"  upper bound (sharp HLS constant): %.2f"%lieb(q))
