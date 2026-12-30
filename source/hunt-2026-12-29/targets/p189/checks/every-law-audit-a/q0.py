# q_0 = || M pi(J) M || on L^2(S^1), Bernoulli law on {0,sigma} with weights (1-p,p)
# Fourier-Galerkin (compression to |k|<=K gives a lower bound that increases to q_0)
import numpy as np, sys
from scipy.sparse.linalg import svds
def piG_columns(Ginv, K, N):
    # matrix of pi(G) in basis e^{ik theta}, |k|<=K, of fixed parity handled later
    th = 2*np.pi*np.arange(N)/N
    x = Ginv[0,0]*np.cos(th)+Ginv[0,1]*np.sin(th)
    y = Ginv[1,0]*np.cos(th)+Ginv[1,1]*np.sin(th)
    r = np.hypot(x,y); thp = np.arctan2(y,x)
    ks = np.arange(-K,K+1)
    out = np.empty((2*K+1,2*K+1),dtype=complex)
    for j,k in enumerate(ks):
        f = np.exp(1j*k*thp)/r
        F = np.fft.fft(f)/N
        out[:,j] = F[ks % N]
    return ks,out
def q0(sigma,p,K,N=None,energy=None):
    N = N or 16*K
    ks,P1 = piG_columns(np.array([[1.,sigma],[0,1.]]),K,N)   # pi(U_{-sigma}), G^{-1}=U_sigma
    M = (1-p)*np.eye(2*K+1)+p*P1
    J = np.diag(np.exp(-1j*ks*np.pi/2))    # pi(J) f(theta)=f(theta-pi/2)
    res=[]
    for par in (0,1):
        idx = (ks%2)==par
        A = M[np.ix_(idx,idx)]@J[np.ix_(idx,idx)]
        if energy is not None:
            ks2,PE = piG_columns(np.array([[1.,-energy],[0,1.]]),K,N)
            A = A@PE[np.ix_(idx,idx)]
        A = A@M[np.ix_(idx,idx)]
        s = np.linalg.svd(A,compute_uv=False)
        res.append(s[0])
    return res
if __name__=="__main__":
    for p in (0.5,0.1):
        for sigma in (0.1,0.3,1.,2.,5.,20.):
            row=[]
            for K in (40,80,160,320):
                row.append(q0(sigma,p,K))
            print("p=%.2f sigma=%6.2f"%(p,sigma)," ".join("K=%d even %.6f odd %.6f;"%(K,*r) for K,r in zip((40,80,160,320),row)))
    # independence of the energy (truncation error visible)
    for e in (0.,0.5,2.,5.):
        print("energy",e,"sigma=1: ",q0(1.,0.5,320,energy=e))
