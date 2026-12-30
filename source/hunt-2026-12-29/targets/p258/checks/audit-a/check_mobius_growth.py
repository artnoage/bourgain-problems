# Illustration only: growth of R_E(n) for lambda*mu and lambda*mu^2; quasi-monotonicity (2.3)
import numpy as np
N=1000000
mu=np.ones(N+1,dtype=np.int8); isp=np.ones(N+1,dtype=bool)
for p in range(2,N+1):
    if isp[p]:
        isp[2*p::p]=False
        mu[p::p]*=-1
        if p*p<=N: mu[p*p::p*p]=0
rng=np.random.default_rng(5)
E=np.concatenate([np.linspace(-1.95,1.95,40)+rng.uniform(-.02,.02,40), rng.uniform(2.05,2.6,5)])
for name,V in (("lambda=1, mu",mu.astype(float)),("lambda=0.5, mu",0.5*mu),("lambda=1, mu^2",(mu.astype(float))**2)):
    p0=np.zeros_like(E); p1=np.ones_like(E); lg=np.zeros_like(E); out={}
    runmax=np.zeros_like(E); worst=np.zeros_like(E)
    for n in range(1,N+1):
        p0,p1=p1,(E-V[n])*p1-p0
        s=np.sqrt(p0*p0+p1*p1); p0/=s; p1/=s; lg+=np.log(s)
        # worst drop (log R(a) - log R(b)) / log b
        if n>1: worst=np.maximum(worst,(runmax-lg)/np.log(n+1))
        runmax=np.maximum(runmax,lg)
        if n in (10**3,10**4,10**5,10**6): out[n]=lg.copy()
    print(name)
    for n in out: print("   n=%7d  log R/n: min %.5f  median %.5f  max %.5f"%(n,(out[n]/n).min(),np.median(out[n]/n),(out[n]/n).max()))
    print("   largest value of [log R(a)-log R(b)]/log b, a<b<=N:  max over E %.3f"%worst.max(), "(Lemma 6 says: <= 2 + O(1/log b) for a.e. E)")
