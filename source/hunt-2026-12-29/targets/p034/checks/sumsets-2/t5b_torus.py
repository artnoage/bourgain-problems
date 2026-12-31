# 2-torus part of the test of Lemma 4 (real Newton-free fixed point; reports conditioning)
import re,sys
src=open('t5_lemma4.py').read()
head=src.split("N=480;")[0]
exec(head)
import numpy as np
M=22; g=np.array([(i,j) for i in range(M) for j in range(M)])
ch2=lambda s: np.exp(2j*np.pi*((g@np.array(s))%M)/M)
res=[]; uns=0; none=0
for trial in range(24):
    k=trial%4
    if k==0: dens=np.exp(1.5*np.cos(2*np.pi*g[:,0]/M)+1.5*np.cos(2*np.pi*(g[:,0]+g[:,1])/M+trial))
    elif k==1: dens=rng.exponential(size=M*M)**2
    elif k==2: dens=1+0.98*np.cos(2*np.pi*(g[:,0]+2*g[:,1])/M)
    else: dens=np.where(rng.random(M*M)<.35,1.0,1e-4)
    nu=dens/dens.sum()
    T=[(0,0),(1,0),(-1,0),(0,1),(0,-1)]+([(1,1),(-1,-1)] if trial%3 else [])
    S={(0,0)}
    for _ in range(2+trial%3): S={(a[0]+t[0],a[1]+t[1]) for a in S for t in T}
    r=test(ch2,S,T,nu)
    if r is None: none+=1
    elif r=='unstable': uns+=1
    else: res.append(r)
print("2-torus: tests",len(res),"unstable",uns,"none",none)
if res: print(" max |K(x,x)-|S||",max(r[2] for r in res)," max marginal error",max(r[3] for r in res)," max(k)-|S|",max(r[4] for r in res)," max ratio lhs/rhs",round(max(r[6] for r in res),4)," |S| up to",max(r[0] for r in res)," iterations up to",max(r[5] for r in res))
