"""Lemma 3.1 (i): sup over J of P_I(omega in S_sigma, kappa in J)/(K^4 q |J|); (ii) linear convergence in h; Monte Carlo."""
import numpy as np
rng=np.random.default_rng(2); TP=2*np.pi
def kap(om,typ,K):
    x=np.tan(om) if typ=='tan1' else 1/np.tan(om)
    if typ in('cot1','tan1'): return x.mean(1),np.abs(x).max(1),np.full(len(x),9.),1+x**2
    q,s=typ; ph=np.exp(-1j*TP*q*np.arange(K)/K); C=x@ph/K; g=C/np.abs(C)
    return x.mean(1)-s*np.abs(C),np.abs(x).max(1),np.abs(C),(1+x**2)*(1-s*np.real(g[:,None]*np.conj(ph)[None,:]))
N=2000000; worst=0
for K in (5,7):
    types=['cot1','tan1']+[(q,s) for q in range(1,(K-1)//2+1) for s in (1,-1)]
    for trial in range(12):
        nI=rng.integers(0,4)
        I=rng.choice(K,nI,replace=False); L=TP if trial%3==0 else rng.uniform(.05,1.); q=1/L
        cen=rng.uniform(0,TP,K)
        om=cen[None,:]+L*(rng.random((N,K))-.5); om[:,I]=cen[I][None,:]
        for t in types:
            k,mx,C,E=kap(om,t,K); ok=(mx<=2*1000.)&(C>=1)
            if ok.sum()<100: continue
            for d in (.02,.1):
                hist,_=np.histogram(k[ok],bins=np.arange(-3,3+d,d)); r=hist.max()/N/(K**4*q*d); worst=max(worst,r)
print('max of P(omega in S, kappa in J)/(K^4 q |J|) over the trials:',worst,'(must be <=1)')
# (ii): E[w^h E_0 | w_0=psi] for K=5 uniform laws, h->0 (common random numbers)
K=5; Xi=20.; N=4000000
def T1(x): return np.clip(2-np.abs(x),0,1)
for t in ('cot1','tan1',(1,1),(2,-1)):
    om=TP*rng.random((N,K)); om[:,0]=.9
    k,mx,C,E=kap(om,t,K); x=np.tan(om) if t=='tan1' else 1/np.tan(om)
    W=np.prod(T1(x/Xi),1)*np.clip(C-1,0,1)
    print(t,'E[w^h E_0|psi=.9] for h=1,.5,.25,.1,.05,.02:',' '.join('%.4f'%(W*E[:,0]*np.maximum(0,1-np.abs(k)/h)/h).mean() for h in (1,.5,.25,.1,.05,.02)))
