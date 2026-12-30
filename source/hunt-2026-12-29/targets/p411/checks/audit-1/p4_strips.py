"""P4: direct test of the statement of Proposition 4.1 in the finite-gap model.
For given E, eps: p(eps) = max over lines y = beta + mu t, |mu|<=1, of
   nu{x in Sigma : dist(E-x,Sigma~)<=eps, |N~(E-x)-beta-mu N(x)|<=eps}.
Prop 4.1 says log(1/eps) <= C (log(1/p))^36, i.e. p(eps) -> 0 (faster than any exp(-(log 1/eps)^{a}), a<1/36 ... ).
We print log p / log eps."""
import numpy as np, sys
from one_particle import dual_bands
def nodes_N(lam,p,q,K):
    """nodes in Sigma_q with equal N-weight 1/(qK) and their N-values (linear in phi inside a band):
    inside a band use x = centre + halfwidth*sin (edge behaviour sqrt); accurate enough for a flatness test"""
    B=dual_bands(lam,p,q)
    k=(np.arange(K)+.5)/K
    x=(B[:,:1]+B[:,1:])/2-(B[:,1:]-B[:,:1])/2*np.cos(np.pi*k)[None,:]
    N=(np.arange(q)[:,None]+k[None,:])/q
    return B,x.ravel(),N.ravel()
def Nfun(B,x):
    q=len(B); j=np.searchsorted(B[:,0],x,side='right')-1
    out=np.zeros_like(x); d=np.zeros_like(x)
    jj=np.clip(j,0,q-1)
    a,b=B[jj,0],B[jj,1]
    c=np.clip((2*x-a-b)/(b-a),-1,1)
    val=(jj+1-np.arccos(c)/np.pi)/q
    out=np.where(j<0,0.0,val)
    # distance to Sigma
    dl=np.where(j<0,B[0,0]-x,np.where(x<=b,0,np.minimum(x-b,np.where(jj+1<q,B[np.clip(jj+1,0,q-1),0]-x,np.inf))))
    return out,dl
def maxstrip(t,y,eps):
    n=len(t); best=0; arg=None
    for i in range(n):
        dt=t-t[i]; dy=y-y[i]
        with np.errstate(divide='ignore',invalid='ignore'):
            m1=(dy-2*eps)/dt; m2=dy/dt
        lo=np.minimum(m1,m2); hi=np.maximum(m1,m2)
        same=(dt==0); base=np.sum(same & (dy>=0)&(dy<=2*eps))
        lo=np.maximum(lo[~same],-1); hi=np.minimum(hi[~same],1)
        ok=lo<=hi; lo=np.sort(lo[ok]); hi=np.sort(hi[ok])
        if len(lo)==0: 
            c=base
        else:
            c=base+np.max(np.arange(1,len(lo)+1)-np.searchsorted(hi,lo,side='left'))
        if c>best: best=c
    return best/1.0
def run(l1,l2,E,p,q,K,epss):
    B1,x,t=nodes_N(l1,p,q,K); B2,_,_=nodes_N(l2,p,q,K)
    y,d=Nfun(B2,E-x)
    r=[]
    for eps in epss:
        ok=d<=eps
        if ok.sum()<2: r.append((eps,ok.sum()/len(t))); continue
        r.append((eps,maxstrip(t[ok],y[ok],eps)/len(t)))
    return r
if __name__=="__main__":
    p,q=89,144; K=8
    epss=[1e-1,3e-2,1e-2,3e-3,1e-3,3e-4,1e-4]
    print("eps:",epss)
    for l1,l2,Es in ((1.2,1.2,(0,1e-3,1e-2,0.1,0.5,1.0,1.8,3.0)),(1.5,1.5,(0,1e-3,1e-2,0.1,0.5,1.0,2.0,4.0)),(2.0,2.0,(0,1e-2,0.1,0.5,1.0,2.0,4.0)),(1.2,2.0,(0,0.1,0.5,1,3)),(1.5,1.6,(0,1e-3,0.1,1,3))):
        for E in Es:
            r=run(l1,l2,E,p,q,K,epss)
            print("lam=(%.1f,%.1f) E=%-6g p(eps)="%(l1,l2,E)," ".join("%.4f"%t[1] for t in r),"  slope last decades: %.2f"%((np.log(max(r[2][1],1e-9))-np.log(max(r[4][1],1e-9)))/np.log(10)),flush=True)
