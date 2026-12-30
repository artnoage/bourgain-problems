# Random test of the counting + Herglotz argument (own derivation, part C) : poles pi_i of g, zeros of f with N_f(J)>=N_g(J)-n
import numpy as np
rng=np.random.default_rng(3)
def runmax(D): return np.maximum.accumulate(D)
worst=0; worst2=0
for trial in range(400):
    P=rng.integers(6,60); n=rng.integers(1,6); s=1.0
    pi=np.sort(rng.uniform(-s,s,P))*rng.choice([1,1e-2])      # poles (zeros of g), possibly clustered
    # zeros of f: delete/perturb poles so that every interval J has N_f(J)>=N_g(J)-n, and add up to 5 extra ones
    keep=np.sort(rng.choice(P,P-rng.integers(0,n+1),replace=False)); shift=rng.integers(0,1+n-(P-len(keep)))
    z=pi[keep].copy()
    for i in range(len(z)):                                   # move each zero inside the gap to the next pole(s)
        j=keep[i]; hi=pi[min(P-1,j+shift)] ; z[i]=rng.uniform(pi[j],hi) if hi>pi[j] else pi[j]
    z=np.sort(np.concatenate([z,rng.uniform(-s,s,rng.integers(0,6))]))
    # check of the counting hypothesis on all intervals between points
    pts=np.sort(np.concatenate([pi,z])); 
    Ng=lambda x:np.searchsorted(pi,x,side='right'); Nf=lambda x:np.searchsorted(z,x,side='right')
    grid=np.concatenate([[-s-1e-9],pts]); D=(Nf(grid)-Ng(grid)).astype(int)
    Dl=(np.searchsorted(z,grid,side='left')-np.searchsorted(pi,grid,side='left')).astype(int)
    m=0; best=0
    seq=np.empty(2*len(grid),int); seq[0::2]=Dl; seq[1::2]=D
    drop=(runmax(seq)-seq).max()
    nn=max(1,int(drop))                                      # smallest n for which N_f(J)>=N_g(J)-n
    # remove zeros at the jumps of the running maximum
    zz=list(z); cur=0; Z=[]; D0=0; ev=sorted([(x,1,'z') for x in z]+[(x,0,'p') for x in pi])   # at coincidences the pole first (D is right-continuous)
    d=0; mx=0
    for x,_,k in ev:
        if k=='z':
            d+=1
            if d>mx: mx=d       # this zero is removed
            else: Z.append(x)
        else: d-=1
    j=P-len(Z); assert 0<=j<=nn,(j,nn)
    Z=np.sort(np.concatenate([Z,np.full(j,s)]))
    # spectral shift between 0 and nn
    u=np.concatenate([rng.uniform(-3*s,3*s,200000)]); 
    logPhi=np.zeros_like(u)
    for a in Z: logPhi+=np.log(np.abs(u-a))
    for a in pi: logPhi-=np.log(np.abs(u-a))
    for K in (1.,2.,4.):
        meas=6*s*np.mean(logPhi<-nn*np.log(1+np.exp(K))); worst=max(worst,meas/(8*s*np.exp(-K)))
    big=np.abs(u)>=2*s; worst2=max(worst2,np.abs(logPhi[big]).max()/nn)
print("max of |{|Phi1|<(1+e^K)^{-n}}|/(8 s e^{-K}) =",round(worst,3)," (bound: 1);  max |log Phi1|/n for |u|>=2s:",round(worst2,3)," (bound: 2)")
