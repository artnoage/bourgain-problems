#!/usr/bin/env python3
"""Audit B: Step 1 of 15.10 in the reduced model: a block {i_-..i_+} of bad corners (|y(xi_i)|_inf = r) is replaced by 0.
F_old - F_new = sum p_i.(differences) + sum (E_i(old)-E_i(new)) with minimal curves on every edge.  Blocks inside the chain, at both ends of the
chain (i_-=1, i_+=N) and blocks whose neighbours are good but not zero."""
import numpy as np
from chain import Chain
rng=np.random.default_rng(3)
def edge(m,W,i,x0,x1,r):
    c=Chain(m,W*W,i,i,h=.25,R=1.); c.gain=np.zeros((0,m+1)); c.K=c.n; c.zm=(np.arange(c.K)+.5)*c.h; best=9e9
    for sc in (.5,2.,8.):
        L=sc/(W*r); z=np.arange(c.K+1)*c.h
        y=c.poly+np.maximum(0,1-z/L)[:,None]*x0+np.maximum(0,1-(z[-1]-z)/L)[:,None]*x1; y[0]=x0; y[-1]=c.poly[-1]+x1
        best=min(best,c.minimize(y)[0])
    return c.p[0][1:]@(x1-x0)+best
for m,W,r,ng,tr in ((6,1.,.5,.05,30),(7,1.,.4,.04,20),(8,1.,.3,.02,10)):
    N=2**(m-1); lo={}
    for t in range(tr):
        n=int(rng.integers(1,5)); where=t%3; im={0:1,1:N-n+1,2:int(rng.integers(2,N-n))}[where]; ip=im+n-1
        xi={i:np.zeros(m+1) for i in range(im-1,ip+2)}
        for i in range(im,ip+1):
            y=rng.uniform(-1,1,m+1)
            if rng.random()<.5: y=rng.choice([-1,1],m+1)*np.linspace(1,1/(m+1),m+1)
            xi[i]=r*y/np.abs(y).max()
        new={i:np.zeros(m+1) for i in xi}
        for i in (im-1,ip+1):
            if 1<=i<=N: xi[i]=new[i]=ng*rng.uniform(-1,1,m+1)
        old_=sum(edge(m,W,i,xi[i],xi[i+1],r) for i in range(im-1,ip+1)); new_=sum(edge(m,W,i,new[i],new[i+1],r) for i in range(im-1,ip+1))
        key=("i_-=1","i_+=N","inside")[where]; lo.setdefault(key,[]).append((old_-new_)/n/(W*r**4))
    print("m=%d N=%d w^.5=%.1f r=%.2f: min (F_old-F_new)/(n w^.5 r^4) = %s"%(m,N,W,r,{k:round(min(v),3) for k,v in lo.items()}),flush=True)
