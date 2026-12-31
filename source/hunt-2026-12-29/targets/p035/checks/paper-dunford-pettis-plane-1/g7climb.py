import numpy as np, itertools, sys, time
sys.argv=['x']
from g7 import ratio
from phi import *
rng=np.random.default_rng(7)
def build(par,q,nS,s):
    # par: per group: log10 p, g, d ; for S-groups the given label (first) has g,d and its own probability
    labels=[];eta=[]
    for m in range(q):
        lp,gv,dv=par[m]; p=10**lp; P=np.array([p,1-p]); g=np.array([gv,0.]); d=np.array([dv,0.])
        labels.append((P,g,d)); eta.append(p*max(abs(gv),abs(dv),1e-9))
    return labels,np.array(eta)
out=[]
t0=time.time()
for (s,q,nS) in [(1,1,0),(1,2,0),(1,2,1),(1,3,1),(1,4,1),(1,5,1),(1,6,1),(2,3,2),(2,4,2),(2,5,2),(3,4,3),(3,5,3)]:
    bestr=0
    for start in range(4):
        par=np.column_stack([rng.uniform(-6,-1,q),rng.choice([-1,1],q)*10**rng.uniform(-2,0,q),rng.choice([-1,1],q)*10**rng.uniform(-1,0,q)])
        def val(par):
            labels,eta=build(par,q,nS,s)
            if np.sqrt(eta).sum()>1: return -1,0
            return ratio(s,eta,labels,0.0,{m:0 for m in range(nS)})
        r,eb=val(par); step=.5
        for it in range(220 if q<5 else 120):
            p2=par+step*rng.normal(size=par.shape)*np.array([1,.3,.3])*(rng.random(par.shape)<.4)
            p2[:,0]=np.clip(p2[:,0],-9,-.4); p2[:,1:]=np.clip(p2[:,1:],-1,1)
            r2,eb2=val(p2)
            if r2>r: par,r,eb=p2,r2,eb2
            elif it%40==39: step*=.7
        if r>bestr: bestr=r; bp=(par.copy(),eb)
    print('s=%d q=%d #S=%d: largest ratio found %.2f at etabar=%.2e  (%.0fs)'%(s,q,nS,bestr,bp[1],time.time()-t0),flush=True)
