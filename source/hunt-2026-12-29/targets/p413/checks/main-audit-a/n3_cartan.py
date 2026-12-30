# N3: Lemma 6.1 with random products; sharp constant c in |{|f|<exp(-cK Xi)}| = 2e^{-K} on [-1/8,1/8]
import numpy as np
rng=np.random.default_rng(3)
th=np.exp(2j*np.pi*np.arange(720)/720)
best=0
for rep in range(3000):
    q=rng.integers(1,60); mode=rep%4
    if mode==0: z=rng.uniform(-1,1,q)*rng.choice([1/8,1/2,1])+0j
    elif mode==1: z=np.repeat(rng.uniform(-1/8,1/8,max(1,q//8)),8)+0j
    elif mode==2: z=rng.uniform(-1,1,q)+1j*rng.uniform(-1,1,q)*rng.choice([1e-3,.1,1])
    else: z=np.cos(np.pi*(np.arange(q)+.5)/q)/8+0j
    f=lambda s: np.log(np.abs(np.asarray(s)[:,None]-z[None,:])+1e-300).sum(1)
    M=f(th).max(); w=np.concatenate([rng.uniform(0,1/8,400)*np.exp(2j*np.pi*rng.uniform(0,1,400)),th[::4]/8]); v=f(w).max()
    # multiply by exp(linear) randomly
    sh=-(M+v)/2; Xi=max(1,(M-v)/2)
    r=z.real[(abs(z.real)<1/8)]
    off=np.concatenate([np.logspace(-14,-2,60),-np.logspace(-14,-2,60)])
    g=np.unique(np.concatenate([np.linspace(-1/8,1/8,8001),np.clip((r[:,None]+off).ravel(),-1/8,1/8)])); m=(g[1:]+g[:-1])/2; wd=np.diff(g)
    lf=f(m)+sh; o=np.argsort(lf); cum=np.cumsum(wd[o]); l=lf[o]
    for K in (1,2,4,8,16):
        i=np.searchsorted(cum,2*np.exp(-K)); best=max(best,-l[min(i,len(l)-1)]/(K*Xi))
print('Lemma 6.1: largest sharp constant found',round(best,3),'(text: 30)')
