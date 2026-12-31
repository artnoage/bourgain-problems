"""Smallest eigenvalue of -D^2H* (from (53.3)) for families with |I| = M fixed and growing number of open gaps; check of (53.4) and of int (l-mu_k)^2 dsigma_k = pi I_k."""
import numpy as np, sys
from gaps import *
rng=np.random.default_rng(1)
def fam(name,N,M):
    n=np.arange(1,N+1.0)
    if name=="flat": I=np.ones(N)
    elif name=="n^-1/2": I=n**-0.5
    elif name=="n^-1": I=n**-1
    elif name=="last": I=np.full(N,1e-4); I[-1]=1
    elif name=="first": I=np.full(N,1e-4); I[0]=1
    elif name=="pair": I=np.full(N,1e-4); I[N//2]=1; I[N//2-1]=1
    elif name=="alt": I=np.where(np.arange(N)%2==0,1.0,1e-3)
    elif name=="rand": I=rng.exponential(size=N)
    elif name=="tiny+": I=10.0**(-rng.uniform(0,6,N))
    return I*M/np.linalg.norm(I)
def continuation(I,q):
    x=None; s=min(1.0,0.5/np.linalg.norm(I)) ; 
    while True:
        try:
            x,c,r=solve(I*s,q,x)
        except Exception as e:
            print("fail",s,e); return None
        if s>=1: return x,c,r
        s2=min(1.0,1.7*s)
        x=x.copy(); N=len(I); x[N+1:]*=np.sqrt(s2/s); s=s2
for M in (1.0,10.0,40.0):
    for name in ("flat","n^-1/2","n^-1","first","last","pair","alt","rand","tiny+"):
        out=[]
        for N in (2,5,10,20):
            I=fam(name,N,M); q=24 if N<=10 else 20
            if M>5: q=40
            t=continuation(I,q)
            if t is None: out.append("fail"); continue
            x,c,r=t; Mx=c.second(); ev=np.linalg.eigvalsh(Mx)
            # sigma_k(G_k), int (l-mu)^2 dsigma
            a=c.psi*np.abs(1+0*c.off)
            # P_(k)/T*(..) = off*P/T/(off-mo) -> d sigma_k = psi*|off*P/T/(off-mo)| d alpha
            num=c.off+(c.C*c.x[None,None,:]).sum(2)
            dsg=np.abs(num/(c.off-c.muo[:,None]))*c.psi*PI/c.q
            sg=dsg.sum(1); m2=((c.off-c.muo[:,None])**2*dsg).sum(1); m1=np.abs(((c.off-c.muo[:,None])*dsg).sum(1))
            low=(-c.rho*sg/m2).min(); chk=np.abs(m2/(PI*c.I)-1).max()
            out.append("N=%d: %.4f/%.3f (53.4)min %.4f, m2=piI %.0e, res %.0e"%(N,ev[0],ev[-1],low,chk,r))
        print("M=%g %-7s"%(M,name)," | ".join(out),flush=True)
