# (1) IDS of a separable potential is the convolution of two one-dimensional ones: box eigenvalues are sums.
# (2) smallest N0 such that 64 N^2 lam^(-N/8) <= 1/2 for all N >= N0, lam = e  (exact comparison with interval arithmetic).
import numpy as np
from mpmath import iv, mp
rng=np.random.default_rng(1)
worst=0
for L in (6,9,12):
    for t in range(5):
        x,y=rng.random(2); w1,w2=(5**.5-1)/2, 2**.5-1; lam=7.0
        f=lambda s: np.cos(2*np.pi*s)+.3*np.sin(4*np.pi*s)
        g=lambda s: 1.7*np.cos(2*np.pi*s)
        T=np.diag(np.ones(L-1),1)+np.diag(np.ones(L-1),-1)
        A=T+lam*np.diag(f(x+w1*np.arange(L))); B=T+lam*np.diag(g(y+w2*np.arange(L)))
        H=np.kron(A,np.eye(L))+np.kron(np.eye(L),B)
        # the same operator written as in 0.1 of the note
        H2=np.zeros((L*L,L*L))
        for a in range(L):
            for b in range(L):
                i=a*L+b; H2[i,i]=lam*(f(x+a*w1)+g(y+b*w2))
                for (c,d) in ((a+1,b),(a-1,b),(a,b+1),(a,b-1)):
                    if 0<=c<L and 0<=d<L: H2[i,c*L+d]=1
        s=np.sort((np.linalg.eigvalsh(A)[:,None]+np.linalg.eigvalsh(B)[None,:]).ravel())
        worst=max(worst,np.abs(H-H2).max(),np.abs(np.linalg.eigvalsh(H2)-s).max())
print("separable: max deviation", worst)
iv.dps=30
def ok(N): 
    v=iv.mpf(64)*N*N*iv.exp(-iv.mpf(N)/8)
    return v.b<=0.5
bad=[N for N in range(1,2000) if not ok(N)]
print("largest N<2000 with 64N^2 e^(-N/8)>1/2:", max(bad), "; N/8-2logN increasing for N>=16")
