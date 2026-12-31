# Number of eigenvalues of H_Q near 0 as a function of the distance xi to a crossing phase, v = cos(2 pi x).
# Box Q = I x I, I=[-N,N], antidiagonal n1+n2=0, theta1 = y0+xi, theta2 = y0+phi+xi, 2*y0+phi = 1/2.
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, sys, time
om=(np.sqrt(5)-1)/2; phi=0.137
def v(x): return np.cos(2*np.pi*x)
def h(x,N,lam):
    n=np.arange(-N,N+1)
    return np.diag(lam*v(x+n*om))+np.diag(np.ones(2*N),1)+np.diag(np.ones(2*N),-1)
def HQ(xi,N,lam,u):
    n=np.arange(-N,N+1); y0=(0.5-phi)/2
    d1=lam*v(y0+xi+n*om); d2=lam*v(y0+phi+xi+n*om)
    D=(d1[:,None]+d2[None,:]).astype(float)
    if u: D[np.arange(2*N+1),np.arange(2*N+1)]+=u
    T=sp.diags([np.ones(2*N),np.ones(2*N)],[1,-1]); I=sp.identity(2*N+1)
    return (sp.kron(T,I)+sp.kron(I,T)+sp.diags(D.ravel())).tocsc()
def inertia_count(A,E):
    # number of eigenvalues < E by sparse LDL is not available: use shift-invert eigs for small windows
    raise NotImplementedError
def near(A,w,k0=200):
    k=min(k0,A.shape[0]-2)
    ev=sla.eigsh(A,k=k,sigma=1e-9,which='LM',return_eigenvectors=False)
    assert np.max(np.abs(ev))>w, "increase k"
    return np.sort(ev[np.abs(ev)<=w])
if __name__=="__main__":
    for lam in (3.,4.,6.):
        for N in (20,40,60):
            y0=(0.5-phi)/2
            E=np.linalg.eigvalsh(h(y0,N,lam))
            dx=1e-6
            slope=(np.linalg.eigvalsh(h(y0+dx,N,lam))-np.linalg.eigvalsh(h(y0-dx,N,lam)))/dx  # b_a = 2 E_a'
            for u in (0.,1.,lam/2,2.5*lam):
                row=[]
                for xi in (0.,1e-6,1e-4,1e-3,1e-2):
                    w=0.05
                    c=len(near(HQ(xi,N,lam,u),w,k0=8*N+60))
                    pred=int(np.sum(np.abs(slope*xi)<=w))
                    row.append((xi,c,pred))
                print(f"lam={lam} N={N} (2N+1={2*N+1}) u={u:5.1f} window 0.05: "+"  ".join(f"xi={a:g}: {b} (b_a xi: {c})" for a,b,c in row),flush=True)
