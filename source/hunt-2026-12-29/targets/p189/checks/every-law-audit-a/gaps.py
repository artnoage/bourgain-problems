import numpy as np
from scipy.linalg import eigh_tridiagonal
rng=np.random.default_rng(11)
for law in ((0,1),(-1,1),(-2,2),(0,0.3)):
    for N in (50,100,200,400,800):
        T=400 if N<=200 else 120
        g=[]
        for _ in range(T):
            V=np.array(law,float)[rng.integers(0,2,N)]
            w=eigh_tridiagonal(V,np.ones(N-1),eigvals_only=True); g.append(np.min(np.diff(w)))
        g=np.sort(np.array(g))
        q=lambda p:g[int(p*(len(g)-1))]
        ex=lambda x:-np.log(max(x,1e-16))/np.log(N)
        print("V in %-10s N=%4d  min gap quantiles 1%%: %.2e (N^-%.2f)  10%%: %.2e (N^-%.2f) median %.2e (N^-%.2f)"%(law,N,q(.01),ex(q(.01)),q(.1),ex(q(.1)),q(.5),ex(q(.5))))
