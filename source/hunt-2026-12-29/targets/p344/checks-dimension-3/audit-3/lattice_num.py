# floating point illustration only (no proof): exponential sums on T^3 at exponents p<4
import numpy as np, sys, time
def grid_norm(a, ks, p, ox=4, ot=4):
    N=ks.max()+1
    mx=int(2**np.ceil(np.log2(ox*N))); 
    tmax=(ks**2).sum(1).max()
    mt=int(2**np.ceil(np.log2(ot*max(tmax,1))))
    return mx,mt
def F_of(a,k1,k2,mx,mt):
    # returns |F| samples in chunks over t
    fr=(k1**2+k2**2)
    for t in range(mt):
        yield t, a*np.exp(2j*np.pi*fr*t/mt)
def norm_and_grad(a,k1,k2,p,mx,mt):
    tot=0.; g=np.zeros_like(a)
    fr=k1**2+k2**2
    ts=np.arange(mt)
    B=64
    for s in range(0,mt,B):
        tt=ts[s:s+B]
        ph=np.exp(2j*np.pi*np.outer(tt,fr)/mt)
        A=np.zeros((len(tt),mx,mx),complex)
        A[:,k1,k2]=a*ph
        F=np.fft.ifft2(A,axes=(1,2))*mx*mx
        ab=np.abs(F); tot+=(ab**p).sum()
        G=np.fft.fft2(F*ab**(p-2),axes=(1,2))/(mx*mx)
        g+=(G[:,k1,k2]*np.conj(ph)).sum(0)
    return tot/(mt*mx*mx), g/mt
def maximise(k1,k2,p,a0,it=60):
    N=max(k1.max(),k2.max())+1
    mx=int(2**np.ceil(np.log2(2.5*N))); mt=int(2**np.ceil(np.log2(2.5*(k1**2+k2**2).max()+2)))
    a=a0/np.linalg.norm(a0); best=0
    for i in range(it):
        v,g=norm_and_grad(a,k1,k2,p,mx,mt)
        best=max(best,v**(1/p)); a=g/np.linalg.norm(g)
    return best,a
rng=np.random.default_rng(1)
for p in (3.0,3.5,3.8):
    print('p =',p)
    for N in (2,3,4,6,8,12):
        K1,K2=np.meshgrid(np.arange(N),np.arange(N),indexing='ij'); k1=K1.ravel();k2=K2.ravel()
        t0=time.time()
        one,_=maximise(k1,k2,p,np.ones(N*N,complex),it=1)
        b1,_=maximise(k1,k2,p,np.ones(N*N,complex)+0.1*rng.normal(size=N*N),it=25 if N>8 else 60)
        b2=0
        for r in range(2 if N>8 else 4):
            b,_=maximise(k1,k2,p,rng.normal(size=N*N)+1j*rng.normal(size=N*N),it=25 if N>8 else 60); b2=max(b2,b)
        print(f'  N={N:3d} constant coeff {one:.4f}  optimised (start const) {b1:.4f}  optimised (random starts) {b2:.4f}   {time.time()-t0:.1f}s',flush=True)
    # Cantor-type sets: digits {0,1}^2 in base 4 (uniform mass at all scales), j levels
    for j in (1,2,3):
        dig=[0]
        for l in range(j): dig=[x+4**l*e for x in dig for e in (0,1)]
        d=np.array(sorted(dig)); K1,K2=np.meshgrid(d,d,indexing='ij'); k1=K1.ravel();k2=K2.ravel()
        if j<=2 or p==3.5:
            v,_=maximise(k1,k2,p,np.ones(len(k1),complex),it=1); print(f'  Cantor levels {j}, #={len(k1)}, constant coeff {v:.4f}',flush=True)
