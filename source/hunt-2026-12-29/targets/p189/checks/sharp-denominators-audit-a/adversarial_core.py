# Re-evaluate the maximising points of adversarial.py with 80 digits, and optimise again with a guard against double-precision breakdown.
import numpy as np, itertools, mpmath as mp
from scipy.optimize import minimize
import warnings; warnings.filterwarnings('ignore')
mp.mp.dps=80
def Lmat(V,b,zero,lib):
    N=len(V); pts=[(a,c) for a in range(1,N+1) for c in range(1,a)]; idx={p:i for i,p in enumerate(pts)}; n=len(pts)
    L=np.zeros((n,n)) if lib=='np' else mp.zeros(n,n)
    for (a,c),i in idx.items():
        L[i,i]=V[a-1]-V[c-1]
        if (a+1,c) in idx: j=idx[(a+1,c)]; L[i,j]=b[a-1]; L[j,i]=b[a-1]
        if (a,c+1) in idx: j=idx[(a,c+1)]; L[i,j]=-b[c-1]; L[j,i]=-b[c-1]
    return L
def ratio_np(V,b):
    N=len(V); J=np.diag(V)+np.diag(b,1)+np.diag(b,-1); w,U=np.linalg.eigh(J); A=U**2
    d=np.abs(np.linalg.eigvalsh(Lmat(V,b,0,'np'))).min(); smin=np.linalg.svd(A,compute_uv=False)[-1]
    Ai=np.linalg.inv(A); best=max(np.linalg.norm(Ai@np.array(y)) for y in itertools.product((-1.,1.),repeat=N) if y[0]==1.)
    return best/(np.sqrt(N)*(1+3*max(1.0,np.abs(b).max())/d)), d, smin
def ratio_mp(V,b):
    N=len(V); V=[mp.mpf(float(x)) for x in V]; b=[mp.mpf(float(x)) for x in b]; J=mp.zeros(N,N)
    for i in range(N): J[i,i]=V[i]
    for i in range(N-1): J[i,i+1]=b[i]; J[i+1,i]=b[i]
    w,U=mp.eigsy(J); A=mp.matrix(N,N)
    for i in range(N):
        for j in range(N): A[i,j]=U[i,j]**2
    d=min(abs(x) for x in mp.eigsy(Lmat(V,b,0,'mp'),eigvals_only=True)); Ai=A**-1; best=mp.mpf(0)
    for y in itertools.product((-1,1),repeat=N):
        if y[0]!=1: continue
        z=Ai*mp.matrix(list(y)); best=max(best,mp.sqrt(sum(t*t for t in z)))
    return best/(mp.sqrt(N)*(1+3*max([mp.mpf(1)]+[abs(x) for x in b])/d)), d, best
