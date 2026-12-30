#!/usr/bin/env python3
"""Audit B: single edges in the reduced model on V_1.  Minimal curves g_i+xi -> g_{i+1}+xi' for random xi, xi' (|y|_inf = r, |y'|_inf = r'),
excess E_i of the minimal curve against the lower bound of Lemma 15.4 (both ends) and the upper bound of Lemma 15.5."""
import numpy as np
from chain import Chain
rng=np.random.default_rng(7)
print("  m   w^.5   r     samples   min E/(w^.5 (r^4+r'^4))   max E/(w^.5 (m+1)(r^2+r'^2))   min E/(w^.5 (r^3+r'^3))")
for m,W in ((3,3.0),(4,2.0),(5,1.0),(6,1.0),(6,.3),(8,1.0),(8,.1)):
    for r in (.3,.1,.03,.01):
        lo=9e9; up=0; lo3=9e9; ns=24 if m<=6 else 8
        for t in range(ns):
            i=int(rng.integers(0,2**(m-1)+1)); c=Chain(m,W*W,i,i,h=.25,R=1.); c.gain=np.zeros((0,m+1)); c.K=c.n
            c.zm=(np.arange(c.K)+.5)*c.h
            def rnd(t):
                y=rng.uniform(-1,1,m+1)
                if t%4==1: y=np.sign(y)*2.0**-np.arange(m,-1,-1)               # concentrated at the last levels
                if t%4==2: y=rng.choice([-1,1],m+1)*np.linspace(1,1/(m+1),m+1)   # spread: | |y_{j+1}|-|y_j| | = r/(m+1)
                if t%4==3: y=rng.choice([-1,1],m+1)*1.0
                return y/np.abs(y).max()
            x0,x1=r*rnd(t),r*rnd(t//4); best=9e9
            for sc in (.3,1.,3.,10.):
                L=sc/(W*r)
                z=np.arange(c.K+1)*c.h; y=c.poly+np.maximum(0,1-z/L)[:,None]*x0+np.maximum(0,1-(z[-1]-z)/L)[:,None]*x1
                y[0]=x0; y[-1]=c.poly[-1]+x1
                f,_=c.minimize(y); best=min(best,f)
            lo=min(lo,best/W/(2*r**4)); up=max(up,best/W/((m+1)*2*r*r)); lo3=min(lo3,best/W/(2*r**3))
        print("%3d  %5.2f  %5.2f   %3d        %10.3f                  %8.4f                      %8.4f"%(m,W,r,ns,lo,up,lo3),flush=True)
