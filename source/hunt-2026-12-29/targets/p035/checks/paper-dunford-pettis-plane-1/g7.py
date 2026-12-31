#!/usr/bin/env python3
"""Lemma G7(i) at one place: exact enumeration of J. ratio = E°|Z_J-Z°|/(etabar^2 Z°), alpha=1, C_1=1."""
import numpy as np, itertools, sys
from phi import Phi,t0_of
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
best={}
def ratio(s,eta,labels,ds,cond):
    """labels[m]=(probabilities, g values, d values); cond=dict m->index"""
    q=len(eta); eb=np.sqrt(eta).sum(); t=np.sqrt(eta)/(16*eb); t0=t0_of(t,eb); beta=1/(eb*np.sqrt(eta)); b=1/(4*s+2)
    Dg2=0.5*(ds**2+sum(beta[m]*np.sum(labels[m][0]*labels[m][2]**2) for m in range(q)))
    g0=np.zeros(q); d0=np.zeros(q)
    for m,i in cond.items(): g0[m]=labels[m][1][i]; d0[m]=labels[m][2][i]
    Z0=Dg2+b*d0@Phi(g0,s,t,t0)[2]@d0
    num=0
    rng_=[ [cond[m]] if m in cond else range(len(labels[m][0])) for m in range(q)]
    for J in itertools.product(*rng_):
        p=1.0
        for m,i in enumerate(J):
            if m not in cond: p*=labels[m][0][i]
        g=np.array([labels[m][1][i] for m,i in enumerate(J)]); d=np.array([labels[m][2][i] for m,i in enumerate(J)])
        if not np.any(g-g0) and not np.any(d-d0): continue
        num+=p*abs(b*d@Phi(g,s,t,t0)[2]@d-b*d0@Phi(g0,s,t,t0)[2]@d0)
    return num/(eb**2*Z0),eb
res=[]
for it in range(int(sys.argv[2]) if len(sys.argv)>2 else 400):
    s=int(rng.integers(1,3)); q=int(rng.integers(1,6))
    labels=[];eta=[]
    for m in range(q):
        k=2
        p=10**rng.uniform(-6,-1,k); 
        gv=rng.choice([-1,1],k)*10**rng.uniform(-3,0,k); dv=rng.choice([-1,1],k)*10**rng.uniform(-3,0,k)
        # eta_m: the smallest number allowed by (G.1) for the functionals g, Dg and their combinations (<= sum p*max(|g|,|d|)); 
        P=np.array(list(p)+[1-p.sum()]); 
        e=np.sum(p*np.maximum(abs(gv),abs(dv))); labels.append((P,np.array(list(gv)+[0.]),np.array(list(dv)+[0.]))); eta.append(e)
    eta=np.array(eta); eb=np.sqrt(eta).sum()
    if eb>1: continue
    ds=rng.choice([0.,1e-2,1.])
    nS=int(rng.integers(0,min(s,q)+1)); S=rng.permutation(q)[:nS]; cond={int(m):int(rng.integers(0,3)) for m in S}
    r,_=ratio(s,eta,labels,ds,cond); res.append((r,s,q,nS,eb,ds))
res.sort(reverse=True); print('cases',len(res)); 
for r in res[:6]: print('ratio %.3f s=%d q=%d #S=%d etabar=%.2e Dg*=%g'%r)
