# Lemma 1(c): sup over arcs of the law of the direction of A_I(e) v  (exact enumeration), Bernoulli {0,sigma}
import numpy as np
def dirs(e,sigma,n,v):
    W=np.array([v],dtype=float)
    for _ in range(n):
        x,y=W[:,0],W[:,1]
        W=np.concatenate([np.stack([(e-s)*x-y,x],1) for s in (0.,sigma)])
        W/=np.linalg.norm(W,axis=1)[:,None]
    return np.sort(np.mod(np.arctan2(W[:,1],W[:,0]),np.pi))
def conc(th,delta):
    # max mass of an arc |<eta,z>|<=delta (eta arbitrary) on projective line = arc of half-width asin(delta)
    w=2*np.arcsin(delta); N=len(th); ext=np.concatenate([th,th+np.pi])
    j=np.searchsorted(ext,ext[:N]+w,side='right')
    return np.max(j-np.arange(N))/N
rng=np.random.default_rng(1)
for sigma in (0.3,1.,2.):
    n=17
    for d in (1e-1,1e-2,1e-3,1e-4,1e-5,1e-6):
        worst=0
        for e in np.concatenate([np.linspace(-3,3+sigma,25),[0.,sigma,1.,-1.]]):
            for t in (0.,0.7,np.pi/2,2.1):
                th=dirs(e,sigma,n,[np.cos(t),np.sin(t)])
                c=conc(th,d)
                if c>worst: worst,ew=c,e
        print("sigma %.1f n=%d delta=%.0e  sup prob=%.5f (e=%.2f)  implied exponent %.3f"%(sigma,n,d,worst,ew,np.log(worst)/np.log(d)))
