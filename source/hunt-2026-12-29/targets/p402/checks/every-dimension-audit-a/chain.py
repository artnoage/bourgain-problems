# Lemma 2(iii): relative error of the matrix product formula, k=1,2, for a generic reflection group in R^3 (longdouble-free, via mpmath-free trick: use composition formula, exact difference formula)
import numpy as np
from refl_core import *
rng=np.random.default_rng(3)
def diff(g,z,w):
    return g.l*g.O@(J(z-g.q)-J(w-g.q))
C=np.array([[0.9,0.1,0.2],[-0.7,0.5,-0.4],[0.1,-0.9,0.5],[-0.3,-0.4,-0.9],[0.2,0.8,0.8],[-0.8,-0.3,0.7]]); r=np.full(6,0.3)
for k in (1,2):
  for tau in (3e-2,1e-2,3e-3,1e-3,3e-4):
    gens,S=words(C,r,tau); worst=0; n=0
    for _ in range(4000):
        idx=rng.integers(0,len(S),2*k+1); W=[S[i] for i in idx]
        if any(W[i].w[-1]==W[i+1].w[0] for i in range(2*k)): continue
        E=W[0]
        for g in W[1:]: E=mul(E,g)
        z=S[rng.integers(len(S))].p; zz=S[rng.integers(len(S))].p
        ak=W[-1]
        if min(np.linalg.norm(z-ak.q),np.linalg.norm(zz-ak.q))<0.3 or np.linalg.norm(z-zz)<1e-3: continue
        lhs=diff(E,z,zz)
        M=np.eye(3); sig=ak.l
        for j in range(k):
            a,b,ap=W[2*j],W[2*j+1],W[2*j+2]
            Z=b.l/tau*Jp(b.p-a.q)@b.O@Jp(ap.p-b.q); M=M@a.O@Z; sig*=a.l*tau
        rhs=sig*M@ak.O@(J(z-ak.q)-J(zz-ak.q))
        worst=max(worst,np.linalg.norm(lhs-rhs)/(sig*np.linalg.norm(z-zz))); n+=1
    print('k',k,'tau',tau,'#S',len(S),'tests',n,'max error/(sigma_A|z-z\'|)/tau =',round(worst/tau,3))
