# Monte Carlo illustrations for D.3 (evidence only)
import numpy as np
from math import gamma as G, exp, log
rng=np.random.default_rng(5)
n=6_000_000
S=rng.gamma(2.0,1.0,n); U=1-rng.random(n)            # density x e^-x ; U in (0,1]
i=np.floor(-np.log2(U)); V=U*2.0**i; s=S*2.0**(-i)   # |gamma|^2=s*V, V=|zeta|^2
V=np.where(V<=.5,1.0,V)
T=s*V
print('KS distance of s*V to Exp(1): %.2e (1/sqrt n=%.1e)'%(np.max(np.abs(np.sort(T)-(-np.log1p(-(np.arange(n)+.5)/n)))[:int(.99*n)]*np.exp(-np.sort(T)[:int(.99*n)])),n**-.5))
# conditional law: |gamma|^2/s uniform on [1/2,1], independent of s
for lo,hi in ((0,1e-3),(1e-3,.1),(.1,1),(1,3),(3,30)):
    w=V[(s>=lo)&(s<hi)]; h=np.histogram(w,bins=5,range=(.5,1))[0]/len(w)
    print('  s in [%g,%g): %7d samples, histogram of |zeta|^2 on 5 cells:'%(lo,hi,len(w)),np.round(h,3))
print('E s=%.4f (<=2)  E s^-1/2=%.4f (<=2)'%(s.mean(),(s**-.5).mean()))
for x in (1e-3,1e-2,.1,.5): print('  P(s<%g)=%.5f <= %.5f=1-e^-x <= x;  P(s>%g)=%.5f <= e^{1-y/2}=%.5f'%(x,(s<x).mean(),1-exp(-x),20*x,(s>20*x).mean(),exp(1-10*x)))
# (G2): sum_{j<=Y} tau_j / (A^{1/2} log(eY)) for some realisations
J=20000; D=np.arange(-60,61); wD=(1+0*D)*np.maximum(1,np.abs(D)).astype(float)**-10
worst=[]
for t in range(300):
    S=rng.gamma(2.0,1.0,J+100); U=1-rng.random(J+100); ss=np.concatenate([[np.nan],S*2.0**(-np.floor(-np.log2(U)))])
    j=np.arange(1,J+1); tau=np.zeros(J)
    for d,w in zip(D,wD):
        k=np.abs(j+d); ok=k>0
        tau[ok]+=w*(1+2*np.sqrt(ss[np.where(ok,k,1)][ok]/ss[j][ok]))
    tau/=j; c=np.cumsum(tau)/(1+np.log(j)); worst.append(c.max())
worst=np.array(worst); print('sup_Y sum tau_j/(A^{1/2}log(eY)) over 300 realisations: median %.1f, 95%% %.1f, max %.1f'%(np.median(worst),np.quantile(worst,.95),worst.max()))
print('=> (G2) needs this to be <= A^{-1/6}; heavy tail P(s_1<x)<=x gives P(sup>z)<~ C z^{-2}')
