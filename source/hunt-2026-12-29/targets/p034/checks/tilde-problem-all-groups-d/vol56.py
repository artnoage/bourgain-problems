# Test of (5.6): vol K(g) <= vol K_0.  Real form on F_2^m, complex form on Z/N.  Bound 3c_* is normalised to 1.
import numpy as np, itertools, sys
from scipy.spatial import HalfspaceIntersection, ConvexHull, QhullError
from scipy.optimize import linprog
rng=np.random.default_rng(20261231)
def vol(H,b):
    """volume of {h: H h <= b}; 0 if no interior"""
    n=H.shape[1]; nr=np.linalg.norm(H,axis=1)
    r=linprog(np.r_[np.zeros(n),-1.0],A_ub=np.c_[H,nr],b_ub=b,bounds=[(None,None)]*n+[(0,None)],method='highs')
    if (not r.success) or r.x[-1]<1e-9: return 0.0
    try:
        hs=HalfspaceIntersection(np.c_[H,-b],r.x[:-1]); return ConvexHull(hs.intersections,qhull_options='QJ Pp').volume
    except QhullError: return float('nan')
def real_test(m,n,s,trials,disjoint):
    pts=list(itertools.product([0,1],repeat=m)); ch=[c for c in pts if any(c)]
    X=np.array([[(-1)**sum(a*b for a,b in zip(c,x)) for c in ch] for x in pts],float)  # points x characters
    worst=0;cnt=0;emp=0
    for _ in range(trials):
        perm=rng.permutation(len(ch)); A1=perm[:n]
        S=perm[n:n+s] if disjoint else rng.permutation(len(ch))[:s]
        M=X[:,A1]; v0=vol(np.r_[M,-M],np.ones(2*len(pts)))
        amp=rng.choice([0.05,0.2,0.5,1.0])
        g0=X[:,S]@(amp*rng.normal(size=len(S))); g1=X[:,S]@(amp*rng.normal(size=len(S)))
        if rng.random()<0.3: g1=-g0         # two-sided case
        v=vol(np.r_[M,-M],np.r_[1+g0,1+g1])
        if v==0: emp+=1
        if v/v0>worst: worst=v/v0
        cnt+=1
    print(f"real F_2^{m}: n={n} |S|={s} disjoint={disjoint}: trials {cnt}, empty {emp}, max vol K(g)/vol K_0 = {worst:.9f}")
real_test(3,3,4,1500,True); real_test(3,4,3,1000,True); real_test(3,3,3,1500,False); real_test(4,4,6,600,True); real_test(3,5,2,300,True)
def cplx_test(N,n,s,trials):
    x=np.arange(N); worst=0; emp=0
    for _ in range(trials):
        ch=np.arange(1,N); A1=rng.permutation(ch)[:n]; S=rng.permutation(ch)[:s]
        E=np.exp(2j*np.pi*np.outer(x,A1)/N); F=np.exp(-2j*np.pi*np.outer(x,S)/N)
        H=np.vstack([np.c_[(1j**j*E).real,-(1j**j*E).imag] for j in range(4)])
        v0=vol(H,np.ones(4*N)); amp=rng.choice([0.05,0.2,0.5])
        b=np.concatenate([1+(F@(amp*(rng.normal(size=s)+1j*rng.normal(size=s)))).real for j in range(4)])
        v=vol(H,b); emp+=(v==0); worst=max(worst,v/v0)
    print(f"complex Z/{N}: n={n} |S|={s}: trials {trials}, empty {emp}, max ratio = {worst:.9f}")
cplx_test(5,2,3,600); cplx_test(7,2,4,400); cplx_test(6,2,3,400)
