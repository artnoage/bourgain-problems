# Lemma 16: V0 random, h_x ~ a_x^{1+kappa'} ; compare eigenfunctions/eigenvalues of V0+h with first order; also crossings / near degeneracies
import numpy as np, scipy.linalg as sl
from scipy.optimize import linear_sum_assignment
rng=np.random.default_rng(5); N=150; n=2*N+1; x=np.arange(-N,N+1)
for A in (1e-1,1e-2,1e-3,1e-4,1e-5):
    a=A*np.exp(-0.01*np.abs(x)); res=[]
    for t in range(40):
        V=rng.uniform(0,4,n); h=a**(33/32)*rng.uniform(-1,1,n)
        E0,P=sl.eigh_tridiagonal(V,np.ones(n-1)); E,Q=sl.eigh_tridiagonal(V+h,np.ones(n-1))
        O=Q.T@P; r,c=linear_sum_assignment(-O**2)   # r: new, c: old
        pi=np.empty(n,int); pi[c]=r
        r0,c0=linear_sum_assignment(-P**2); lab=np.empty(n,int); lab[c0]=r0   # label of phi: site
        aj=np.empty(n); aj[r0]=a[c0] if False else 0
        site=np.empty(n,int); site[c0]=r0
        cen=np.empty(n,int); cen[c0]=r0
        s=np.empty(n,int); s[c0]=np.arange(n)[r0]
        S=(P**2).T@h; dE=E[pi]-E0-S; mism=1-O[pi,np.arange(n)]**2
        sgn=np.sign(O[pi,np.arange(n)]); d=np.max(np.abs(Q[:,pi]*sgn-P),axis=0)
        res.append((np.max(np.abs(dE)),np.median(np.abs(dE)),np.max(mism),np.median(mism),np.max(d),np.median(d),np.min(np.diff(E0)),np.sum(pi!=np.arange(n))))
    R=np.array(res); print('A=%.0e  a^{2k+2}=%.1e: |dE-Sh| max %.1e med %.1e | 1-O^2 max %.1e med %.1e | sup|psi-phi| max %.1e med %.1e | min gap %.1e | order changes %d'%(A,A**(66/32),R[:,0].max(),np.median(R[:,1]),R[:,2].max(),np.median(R[:,3]),R[:,4].max(),np.median(R[:,5]),R[:,6].min(),R[:,7].sum()))
