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
rng=np.random.default_rng(9)
for guard in (0,1e-7):
    for N in (2,3,4,5,6):
        top=(0,None)
        for t in range(60 if N<6 else 20):
            def f(z):
                V=z[:N]*3; b=np.tanh(z[N:])+1e-9
                try: r,d,s=ratio_np(V,b)
                except np.linalg.LinAlgError: return 0
                return -r if (d>guard and s>guard) else 0
            z0=rng.normal(size=2*N-1)*rng.choice([.05,.3,1,2]); r=minimize(f,z0,method='Nelder-Mead',options=dict(maxiter=3000,maxfev=3000,xatol=1e-6,fatol=1e-9))
            if -r.fun>top[0]: top=(-r.fun,r.x.copy())
        z=top[1]; V=z[:N]*3; b=np.tanh(z[N:])+1e-9; rn=ratio_np(V,b); rm=ratio_mp(V,b)
        print('guard %.0e N=%d: double %.6g (dist %.2e, smin %.2e) | 80 digits: ratio %s, dist(0,spec L) %s, sup|c|_2/max|a| %s'%(guard,N,rn[0],rn[1],rn[2],mp.nstr(rm[0],8),mp.nstr(rm[1],5),mp.nstr(rm[2],5)),flush=True)
        print('      V=',np.array2string(V,precision=17),' b=',np.array2string(b,precision=17),flush=True)
