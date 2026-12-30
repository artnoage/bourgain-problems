import numpy as np
from scipy.linalg import eigh_tridiagonal
rng=np.random.default_rng(5)
for W in (1.,2.,4.):
    N=1000; tmin=0
    for s in range(6):
        E,U=eigh_tridiagonal(rng.uniform(0,W,2*N+1),np.ones(2*N)); xb=np.abs(U).argmax(0); U=U[:,np.argsort(xb,kind='stable')]
        w=np.maximum(1,np.abs(np.arange(-N,N+1))); tmin=max(tmin,((U**4).sum(0)**(-1/3)/w).max())
    print('W=%g: smallest t for which sum phi_j^4 >= (t w_j)^-3 for all j (6 samples, N=1000): %.2f'%(W,tmin))
