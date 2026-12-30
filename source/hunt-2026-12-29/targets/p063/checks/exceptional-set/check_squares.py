import numpy as np
def data(p,ts):
    V=(np.arange(p)**2)%p
    worstN=0;worstEta=0
    for t in ts:
        u=np.exp(2j*np.pi*t*V/p); mu=u.mean(); s2=1-abs(mu)**2
        if s2<1e-14: continue
        r=(np.mean(abs(u-mu)**4))**0.25/np.sqrt(s2)
        F=np.fft.fft(u); R=np.fft.ifft(abs(F)**2)/p-abs(mu)**2
        worstN=max(worstN,r); worstEta=max(worstEta,abs(R[1:]).max())
    return worstN,worstEta
rng=np.random.default_rng(1)
for p in [3,5,7,11,13,31,101,307,1009,4001]:
    ts=np.concatenate([np.linspace(1e-3,1,60),np.linspace(1,p/2,200),rng.uniform(0,p,200),np.arange(1,min(p,50))])
    a,b=data(p,ts)
    print(p,'max L4/L2 =%.3f'%a,' eta=%.3f'%b,' eta*sqrt(p)/log(p)^2=%.3f'%(b*np.sqrt(p)/np.log(p)**2))
