# n=2, p=4: exact counting on T^2, and near-solutions for general rho-separated sets
import numpy as np, itertools, sys
from collections import Counter
rng=np.random.default_rng(1)
# (a) only trivial solutions of k1+k2=k3+k4, k1^2+k2^2=k3^2+k4^2 (exact integers)
for N in (20,60,150):
    c=Counter()
    for k in range(1,N+1):
        for l in range(1,N+1):
            c[(k+l,k*k+l*l)]+=1
    E=sum(v*v for v in c.values())
    print("N",N,"energy",E,"2N^2-N",2*N*N-N, E==2*N*N-N)
# (b) FFT check of ||sum a_k e(kx+k^2 t)||_4^4 = 2(sum|a|^2)^2 - sum|a|^4
N=24
a=rng.normal(size=N)+1j*rng.normal(size=N)
M1=8*N; M2=8*N*N
k=np.arange(1,N+1)
tot=0
for t in range(M2):
    v=np.zeros(M1,complex); v[k]=a*np.exp(2j*np.pi*((k*k*t)%M2)/M2)
    f=np.fft.ifft(v)*M1
    tot+=np.sum(np.abs(f)**4)
print("FFT",tot/(M1*M2),"formula",2*np.sum(abs(a)**2)**2-np.sum(abs(a)**4))
# (c) sup over |a| of ratio to N^{1/2-1/r}||a||_r is <= 2^{1/4}: (2 S2^2 - S4)^{1/4} <= 2^{1/4} S2^{1/2} <= 2^{1/4} N^{1/2-1/r}||a||_r
for r in (2.1,3,4,8,np.inf):
    worst=0
    for N in (4,16,64,256):
        for kind in range(6):
            if kind==0: x=np.ones(N)
            elif kind==1: x=np.abs(rng.normal(size=N))
            elif kind==2: x=np.arange(1,N+1)**-0.5
            elif kind==3: x=np.arange(1,N+1)**(-1/r if r<np.inf else 0.0)
            elif kind==4: x=np.zeros(N); x[:max(1,N//8)]=1
            else: x=np.exp(rng.normal(size=N)*2)
            S2=np.sum(x**2); S4=np.sum(x**4)
            nr=np.max(x) if r==np.inf else np.sum(x**r)**(1/r)
            worst=max(worst,(2*S2**2-S4)**.25/(N**(.5-(0 if r==np.inf else 1/r))*nr))
    print("r",r,"max ratio",worst,"bound",2**.25)
