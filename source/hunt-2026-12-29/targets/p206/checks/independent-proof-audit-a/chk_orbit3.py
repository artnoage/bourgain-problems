"""Static problem on orbits with the diagonal scaling D^{-1/2} A D^{-1/2} (D = diagonal of the quadratic form A).
The scaling removes the finite-size effect of points which have only few resonant lines (small sampled profile);
the exact statement to be tested is: the only small eigenvalue belongs to the direction sin 2Psi."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, sys, time
from chk_orbit2 import build
TP=2*np.pi
def scaled(Bs,n):
    D=np.zeros(n)
    for B in Bs:
        D+=np.bincount(B.indices,weights=(B.data.astype(np.float64)**2),minlength=n)
    D*=n
    return D
def run(label,Bs,n,Psi,k=3,tol=1e-5):
    t=time.time(); D=scaled(Bs,n); dmin=np.quantile(D,[0,.001,.01,.5])
    good=D>0; S=np.where(good,1/np.sqrt(np.where(good,D,1)),0)
    BT=[B.T.tocsr() for B in Bs]
    def A(x):
        x=np.asarray(x).ravel()*S; y=np.zeros(n); xf=x.astype(np.float32)
        for B,C in zip(Bs,BT): y+=C@(B@xf)
        return y*n*S
    A0=sla.LinearOperator((n,n),matvec=A,dtype=np.float64)
    lm=sla.eigsh(A0,k=1,which='LA',tol=1e-2,return_eigenvectors=False)[0]*1.03
    Op=sla.LinearOperator((n,n),matvec=lambda x: lm*np.asarray(x).ravel()-A(x),dtype=np.float64)
    ev,U=sla.eigsh(Op,k=k,which='LA',tol=tol,ncv=30,maxiter=400)
    o=np.argsort(-ev); ev=lm-ev[o]; U=U[:,o]
    s=np.sin(2*Psi)*np.sqrt(D); s/=np.linalg.norm(s)
    ray=float(s@A(s))
    print('%s: points %d, points without any resonant line %d, D quantiles(0,.001,.01,.5) %s, eig %s (max %.3g), corr with sqrt(D) sin 2Psi %s, Rayleigh quotient of sin 2Psi %.3g [%.0fs]'%(
        label,n,int((~good).sum()),' '.join('%.3g'%x for x in dmin),' '.join('%.4g'%x for x in ev),lm,' '.join('%.4f'%abs(U[:,i]@s) for i in range(k)),ray,time.time()-t),flush=True)
if __name__=='__main__':
    rng=np.random.default_rng(8)
    for (N,M,hs) in ((5,4,(.1,.03)),(5,5,(.1,.03)),(7,3,(.1,)),(7,4,(.1,.03))):
        n=N**(M+1); Psi=rng.random(n)*TP
        for h in hs:
            B=build(N,M,Psi,N,h,30.,1/(N+1)); run('N=%d M=%d h=%.2f'%(N,M,h),[B],n,Psi)
    n=35**4; Psi=rng.random(n)*TP; h=.1
    B5=build(35,3,Psi,5,h,30.,1/12); B7=build(35,3,Psi,7,h,30.,1/16)
    run('N=35 M=3 h=.1, primes 5 and 7',[B5,B7],n,Psi,k=2,tol=1e-4)
