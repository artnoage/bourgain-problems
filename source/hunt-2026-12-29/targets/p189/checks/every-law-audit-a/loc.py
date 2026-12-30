# Test of Proposition A(b) for Bernoulli potentials: for every eigenvector phi_i of H_Lambda (n points) with centre x_i
# compute  rate(i,x) = -log|phi_i(x)| / |x-x_i|  for |x-x_i| >= C sqrt(n)  and take the minimum over i and x.
# The tails are computed by two-sided recursion (stable), not taken from the eigensolver.
import numpy as np, sys, time
from scipy.linalg import eigh_tridiagonal
rng=np.random.default_rng(20261230)
def tails(V,E):
    n=len(V); m=len(E)
    # left solution: phi(-1)=0, phi(0)=1, log scale
    L=np.zeros((n,m)); a=np.zeros(m); b=np.ones(m); s=np.zeros(m)
    L[0]=0.0
    for x in range(n-1):
        c=(E-V[x])*b-a
        a,b=b,c
        nr=np.maximum(np.abs(a),np.abs(b)); a=a/nr; b=b/nr; s=s+np.log(nr)
        L[x+1]=s+np.log(np.maximum(np.abs(b),1e-300))
    R=np.zeros((n,m)); a=np.zeros(m); b=np.ones(m); s=np.zeros(m)
    for x in range(n-1,0,-1):
        c=(E-V[x])*b-a
        a,b=b,c
        nr=np.maximum(np.abs(a),np.abs(b)); a=a/nr; b=b/nr; s=s+np.log(nr)
        R[x-1]=s+np.log(np.maximum(np.abs(b),1e-300))
    return L,R
def run(sigma,p,n,ns,Cs):
    out={C:[] for C in Cs}; ends={C:[] for C in Cs}
    for _ in range(ns):
        V=sigma*(rng.random(n)<p).astype(float)
        E,U=eigh_tridiagonal(V,np.ones(n-1))
        c=np.argmax(np.abs(U)>=np.max(np.abs(U),axis=0)*(1-1e-9),axis=0)
        L,R=tails(V,E)
        idx=np.arange(n)
        logc=np.log(np.abs(U[c,idx]))
        X=idx[:,None]; dist=np.abs(X-c[None,:])
        lg=np.where(X<=c[None,:],L-L[c,idx][None,:],R-R[c,idx][None,:])+logc[None,:]
        rate=np.where(dist>0,-lg/np.maximum(dist,1),np.inf)
        near=(c<2*np.sqrt(n))|(c>n-1-2*np.sqrt(n))
        for C in Cs:
            m=np.where(dist>=C*np.sqrt(n),rate,np.inf)
            if np.isfinite(m).any():
                out[C].append(m.min())
                if near.any(): ends[C].append(m[:,near].min())
    return out,ends
if __name__=="__main__":
    Cs=[1,2,4]
    for sigma,p in [(1.0,0.5),(2.0,0.5),(1.0,0.1),(4.0,0.5)]:
        for n,ns in [(100,400),(200,400),(400,300),(800,150),(1600,60)]:
            t=time.time()
            o,e=run(sigma,p,n,ns,Cs)
            print("sigma=%g p=%g n=%d"%(sigma,p,n)," ".join("C=%d: min %.4f med %.4f (ends min %.4f)"%(C,min(o[C]),np.median(o[C]),min(e[C])) for C in Cs if o[C]),"%.0fs"%(time.time()-t),flush=True)
