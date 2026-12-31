# upper edge (in s) of the band of H near f(0)=u*lambda, u=2.5, on a strip, for increasing lambda, versus the edge of the spectrum of the limit chain
import numpy as np, scipy.sparse as sps, scipy.sparse.linalg as sla, sys
from helper import *
from scipy.linalg import eigh_tridiagonal
def edge(lam,u,T=400,W=4,th=0.1234):
    H,arr=build(v,lam,{0:u},0.0,gold,th,W,T)
    w=sla.eigsh(H,k=1,which='LA',return_eigenvectors=False,tol=1e-12,maxiter=200000,ncv=60)[0]
    return (w-lam*u)*lam
# limit chain: J_{n+1}+J_{n-1}=(2+s p_n)J_n, i.e. generalized eigenvalue problem (Delta-2)J = s p J ; p<0 for u=2.5: s = largest eigenvalue of (-p)^{-1/2}(2-Delta)(-p)^{-1/2}
def limedge(u,N=3000,th=0.1234):
    n=np.arange(N); x=th+n*gold; dp=v(x+gold)-v(x)-u; dm=v(x)-v(x+gold)-u; p=dp*dm/(-2*u)
    g=1/np.sqrt(-p); return eigh_tridiagonal(2*g*g,-g[:-1]*g[1:],eigvals_only=True,select='i',select_range=(N-1,N-1))[0]
u=2.5; L=limedge(u)
print("limit chain: s_max = %.5f"%L, " s_max/(lambda r_omega)=%.4f"%(L*np.sin(np.pi*gold)**2/(2*u)))
for lam in (10.,20.,40.,80.,160.):
    e=edge(lam,u); print("lambda=%5.0f  s_max=%.5f   difference=%.5f   difference*lambda^2=%.3f"%(lam,e,e-L,(e-L)*lam**2))
