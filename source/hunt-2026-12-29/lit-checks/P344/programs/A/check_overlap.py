# Overlap counts (sampled, floating point) with NON-quadratic phases.
#  (I)  d=1: parallelograms Q_ij of 2.2.1 (enlarged): how many contain a given point.
#  (II) Lemma 2.2, d=3, d0=1,2,3: product rectangles (i,j) in the variables (v.xi, tau) after the shear;
#       compare the number of pairs whose TRUE supports meet a small box s_* x b with the claim b/(D s_*).
import numpy as np
from collections import defaultdict
rng=np.random.default_rng(3)
# ---------- (I)
ph =lambda x: .5*x*x+.12*np.sin(2*x)+.05*np.cos(3*x+1)
dph=lambda x: x+.24*np.cos(2*x)-.15*np.sin(3*x+1)          # second derivative >= 1-.48-.45 = .07 > 0
C=2.
for s in (1/16,1/64,1/256,1/1024):
    c=np.arange(-1,1,s); n=len(c); i,j=np.triu_indices(n)
    y0=(c[i]+c[j])/2; r=(c[j]-c[i])/2; tc=ph(c[i])+ph(c[j])
    mx=0
    for _ in range(150):
        k=rng.integers(len(i)) if rng.random()<.6 else np.argmin(np.abs(r-rng.uniform(0,3*s))+np.abs(y0-rng.uniform(-1,1)))
        xi=2*y0[k]+rng.uniform(-C,C)*s; tau=tc[k]+dph(y0[k])*(xi-2*y0[k])+rng.uniform(-C,C)*s*(s+r[k])
        cnt=((np.abs(xi-2*y0)<=C*s)&(np.abs(tau-tc-dph(y0)*(xi-2*y0))<=C*s*(s+r))).sum()
        mx=max(mx,cnt)
    print("d=1  s=1/%d  caps=%d  max number of enlarged parallelograms at a point: %d"%(round(1/s),n,mx))
# ---------- (II)
M=rng.normal(size=(3,3)); M=.15*M/np.linalg.norm(M,2)
def phi(x):  return .5*(x**2).sum(-1)+.10*np.sin(x@np.array([1.,.7,-.4]))+.06*np.cos(x@np.array([-.5,1.1,.9])+.3)+.5*np.einsum('...i,ij,...j',x,M+M.T,x)*.5
def grad(x):
    k1=np.array([1.,.7,-.4]);k2=np.array([-.5,1.1,.9])
    return x+.10*np.cos(x@k1)[...,None]*k1-.06*np.sin(x@k2+.3)[...,None]*k2+.5*x@(M+M.T)
def family(cen,L,l,s):       # grid centres of sZ^3 within B0 s of the plane cen+span L, within l of cen
    d0=L.shape[1]; out=set()
    t=np.arange(-l,l+s/2,s/2); g=np.stack(np.meshgrid(*[t]*d0,indexing='ij'),-1).reshape(-1,d0)
    p=np.rint((cen+g@L.T)/s).astype(int)
    p=np.unique(p,axis=0)*s; return p[np.linalg.norm(p-cen,axis=1)<=l]
for d0 in (1,2,3):
    for (s,l,D) in ((.004,.03,.4),(.002,.03,.4),(.001,.03,.4),(.002,.06,.7),(.004,.06,.7)):
        if d0==3 and l/s>16: continue
        Qm,_=np.linalg.qr(rng.normal(size=(3,3))); L=Qm[:,:d0]
        c0=rng.normal(size=3)*.2; e=L@rng.normal(size=d0); e/=np.linalg.norm(e); c1=c0+D*e
        P=family(c0,L,l,s); R=family(c1,L,l,s)
        c=P[0]; c=c0+L@(L.T@(c-c0)); cp=R[0]; cp=c0+L@(L.T@(cp-c0))
        Del=grad(cp)-grad(c); pD=L@(L.T@Del); v=pD/np.linalg.norm(pD)
        i=np.floor((P-c)@v/s).astype(int); j=np.floor((R-cp)@v/s).astype(int)
        b=D*s+l*l
        # sample points of the supports of the products and record the cell of size s x b they fall in
        n=400000; a=rng.integers(len(P),size=n); e2=rng.integers(len(R),size=n)
        x=P[a]+rng.uniform(-1,1,(n,3))*s; y=R[e2]+rng.uniform(-1,1,(n,3))*s
        tx=phi(x)-phi(c)-(x-c)@grad(c); ty=phi(y)-phi(cp)-(y-cp)@grad(c)
        X=np.floor(((x-c)@v+(y-cp)@v)/s).astype(int); Tm=np.floor((tx+ty)/b).astype(int)
        S=defaultdict(set)
        for q in zip(X,Tm,i[a],j[e2]): S[q[:2]].add(q[2:])
        mx=max(len(z) for z in S.values())
        err=np.abs(tx+ty-j[e2]*s*np.linalg.norm(pD)).max()/b
        print("d0=%d s=%.3f l=%.2f D=%.1f caps %5d,%5d  strips %3d,%3d  |tau+tau'-j s|pi Delta||/b<=%.2f  pairs per cell %3d  b/(Ds)=%.2f  ratio %.1f  |pi Delta|/D=%.2f"%(d0,s,l,D,len(P),len(R),len(set(i)),len(set(j)),err,mx,b/(D*s),mx/(b/(D*s)),np.linalg.norm(pD)/D))
