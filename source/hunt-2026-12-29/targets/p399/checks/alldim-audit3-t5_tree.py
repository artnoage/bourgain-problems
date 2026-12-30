# 1-D test of the mechanism of Prop 3.1: spectrum in Z whose tree has holes only at POINT-DEPENDENT good levels (half of the levels on each path),
# X1 porous on all scales (base-4 Cantor set, digits {0,2} or {0,3}). Norm of 1_X F_N 1_Z on Z_N, N=4^n (unitary DFT), by dense SVD / power iteration.
import numpy as np, sys
from scipy.sparse.linalg import svds, LinearOperator
rng=np.random.default_rng(5)
def cantor(n,D):
    S=np.array([0])
    for _ in range(n): S=(4*S[:,None]+np.array(D)[None,:]).ravel()
    return S
def tree(n,mode):
    # nodes: (prefix value, number of good levels still to be used); digits from coarse to fine
    nodes=[(0,(n+1)//2)]
    for k in range(n):
        rest=n-k; new=[]
        for v,g in nodes:
            if mode=='first': good=g>0
            elif mode=='last': good=(rest<=g)
            elif mode=='alt': good=(k%2==0) and g>0
            else: good=(g>0) and (rest<=g or rng.random()<g/rest)
            if good:
                ds=rng.choice(4,3,replace=False)   # only one hole of size 1/4
                new+= [(4*v+d,g-1) for d in ds]
            else: new+=[(4*v+d,g) for d in range(4)]
        nodes=new
    return np.array(sorted(v for v,_ in nodes))
def norm(X,Z,N):
    ix=np.zeros(N,bool); iz=np.zeros(N,bool); ix[X]=1; iz[Z]=1
    if N<=1024:
        F=np.exp(-2j*np.pi*np.outer(X,Z)/N)/np.sqrt(N); return np.linalg.norm(F,2)
    v=rng.normal(size=N)+1j*rng.normal(size=N); v*=iz; s=0
    for it in range(600):
        v/=np.linalg.norm(v); w=np.fft.ifft(np.fft.fft(v)*ix)*iz; s2=np.linalg.norm(w); v=w
        if it>50 and abs(s2-s)<1e-9: break
        s=s2
    return np.sqrt(s2)
for D in ([0,2],[0,3],[0,1,3]):
    for mode in ('first','last','alt','random'):
        out=[]
        for n in range(2,10):
            N=4**n; X=cantor(n,D); vals=[norm(X,tree(n,mode),N) for _ in range(3 if n<8 else 1)]
            out.append(max(vals))
        print(D,mode,' '.join('%.4f'%x for x in out),'  mean decay exponent per level (base 4): %.3f'%(np.log(out[2]/out[-1])/np.log(4)/(len(out)-3)))
