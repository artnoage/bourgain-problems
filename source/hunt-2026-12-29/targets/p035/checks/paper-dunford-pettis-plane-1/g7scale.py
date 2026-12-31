import numpy as np, sys, time
sys.argv=['x','0','1']
from g7 import ratio
rng=np.random.default_rng(11)
def build(par,q):
    labels=[];eta=[]
    for m in range(q):
        lp,gv,dv=par[m]; p=10**lp; labels.append((np.array([p,1-p]),np.array([gv,0.]),np.array([dv,0.]))); eta.append(p*max(abs(gv),abs(dv),1e-9))
    return labels,np.array(eta)
t0=time.time()
for s,q,nS in [(1,2,1),(1,4,1),(2,4,2)]:
    for cap in [1,1e-1,1e-2,1e-3,1e-4]:
        bestr=0
        for start in range(6):
            lo=2*np.log10(cap/q)-2; hi=2*np.log10(cap/q)
            par=np.column_stack([rng.uniform(lo,min(hi,-.4),q),rng.choice([-1,1],q)*10**rng.uniform(-2,0,q),rng.choice([-1,1],q)*10**rng.uniform(-1,0,q)])
            def val(par):
                labels,eta=build(par,q)
                if np.sqrt(eta).sum()>cap: return -1,0
                return ratio(s,eta,labels,0.0,{m:0 for m in range(nS)})
            r,eb=val(par); step=.5
            for it in range(260):
                p2=par+step*rng.normal(size=par.shape)*np.array([1,.3,.3])*(rng.random(par.shape)<.4)
                p2[:,0]=np.clip(p2[:,0],-14,-.4); p2[:,1:]=np.clip(p2[:,1:],-1,1)
                r2,eb2=val(p2)
                if r2>r: par,r,eb=p2,r2,eb2
                elif it%40==39: step*=.7
            if r>bestr: bestr=r; bp=(par.copy(),eb)
        print('s=%d q=%d #S=%d cap on etabar %.0e: largest ratio %.2f at %.2e (%.0fs)'%(s,q,nS,cap,bestr,bp[1],time.time()-t0),flush=True)
