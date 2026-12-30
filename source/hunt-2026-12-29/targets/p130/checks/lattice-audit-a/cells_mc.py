# Monte Carlo check of Section 2.2 (d=1, case (G)): S = A^gamma S_1, P(S > A^(gamma/2)) <= C A^(gamma/2).
import numpy as np
rng=np.random.default_rng(7)
def S1(n,M,r,kappa,ns):
    vs=2*kappa; h=0.5-kappa
    j=np.arange(-n,n+1); w=np.maximum(1,abs(j)).astype(float); a=w**(-M)
    u=rng.exponential(size=(ns,2*n+1))
    k=np.floor(-np.log2(u)); lo=np.where(u<1,2.0**(-k-1),np.floor(u)); hi=np.where(u<1,2.0**(-k),np.floor(u)+1)
    assert np.all(hi-lo<=lo*(1+1e-12)) and np.all(hi<=2*u*(1+1e-12)) and np.all(hi-lo>=0.5*np.minimum(1,u)*(1-1e-12)) and np.all(hi-lo<=1)
    up=a*hi; de=a*(hi-lo)
    for i in range(1,2*n+1): up[:,i]=np.maximum(up[:,i],up[:,i-1]/2); de[:,i]=np.minimum(de[:,i],2*de[:,i-1])
    for i in range(2*n-1,-1,-1): up[:,i]=np.maximum(up[:,i],up[:,i+1]/2); de[:,i]=np.minimum(de[:,i],2*de[:,i+1])
    return ((up**(r+1)/de**(2+vs))**h).sum(1), (r-1-vs)*h
for (M,r,kappa) in [(3,2,.05),(2.6,2,.05),(1.5,3,.05)]:
    s,g=S1(300,M,r,kappa,40000)
    print('M=%g r=%g kappa=%g gamma=%.3f M*gamma=%.3f (>1), (2+vs)(1/2-kappa)=%.3f, mean S_1=%.3g, median %.3g'%(M,r,kappa,g,M*g,(2+2*kappa)*(.5-kappa),s.mean(),np.median(s)))
    print('   A, P(S>A^(g/2)), ratio to A^(g/2):',[(A,round(float((s*A**g>A**(g/2)).mean()),4),round(float((s*A**g>A**(g/2)).mean()/A**(g/2)),2)) for A in (1e-6,1e-9,1e-12,1e-15,1e-18)])
