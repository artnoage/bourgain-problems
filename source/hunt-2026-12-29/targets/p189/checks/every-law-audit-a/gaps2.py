# Prop B: smallest gaps, double precision; the smallest gap of every sample class is computed again with 60 digits (Sturm counts and bisection)
import numpy as np, mpmath as mp
from scipy.linalg import eigh_tridiagonal
mp.mp.dps=60
def eig_bisect(V,k,lo,hi):
    # k-th eigenvalue (0-based, increasing); N(e)=#{eigenvalues<e}
    n=len(V)
    def below(e):
        c=0; q=None
        for v in V:
            q=(v-e)-(1/q if q is not None else 0)
            if q==0: q=mp.mpf(10)**(-58)
            if q<0: c+=1
        return c
    lo,hi=mp.mpf(lo),mp.mpf(hi)
    for _ in range(150):
        m=(lo+hi)/2
        if below(m)>k: hi=m
        else: lo=m
        if hi-lo<mp.mpf(10)**(-40): break
    return (lo+hi)/2
rng=np.random.default_rng(11)
for law in ((0,1),(-1,1),(-2,2),(0,0.3)):
    for N in (50,100,200,400,800):
        T=2000 if N<=200 else 500
        g=[]; best=(9,None,None)
        for _ in range(T):
            V=np.array(law,float)[rng.integers(0,2,N)]
            w=eigh_tridiagonal(V,np.ones(N-1),eigvals_only=True); d=np.diff(w); i=int(np.argmin(d)); g.append(d[i])
            if d[i]<best[0]: best=(d[i],V.copy(),i,w[i],w[i+1])
        g=np.sort(np.array(g)); q=lambda p:g[int(p*(len(g)-1))]; ex=lambda x:-np.log(max(float(x),1e-300))/np.log(N)
        V=[mp.mpf(float(v)) for v in best[1]]; i=best[2]
        a=eig_bisect(V,i,best[3]-1e-9,best[3]+1e-9) ; b=eig_bisect(V,i+1,best[4]-1e-9,best[4]+1e-9)
        print("V in %-9s N=%4d T=%d: median N^-%.2f, 1%%: N^-%.2f, minimum (double) %.3e (60 digits) %s = N^-%.2f"%(law,N,T,ex(q(.5)),ex(q(.01)),best[0],mp.nstr(b-a,5),ex(b-a)),flush=True)
