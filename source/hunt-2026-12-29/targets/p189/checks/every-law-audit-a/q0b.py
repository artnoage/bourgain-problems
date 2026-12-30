# q_0 = ||M pi(J) M|| for Bernoulli {0,s}: second, independent discretisation (even functions, L^2(R,dx), x=v1/v2,
# piecewise |x|^{-1/2} functions on a logarithmic grid which is invariant under x -> -1/x)
import numpy as np, scipy.sparse as sp, sys, time
from scipy.sparse.linalg import LinearOperator, eigsh
def build(s,h,L):
    K=int(round(L/h)); 
    g=np.exp(h*np.arange(-K,K+1))            # positive breakpoints
    pts=np.concatenate([-g[::-1],g])          # sorted; cells: negative side 0..2K-1, gap cell 2K (|x|<e^-L), positive 2K+1..4K
    ncell=len(pts)-1; gap=2*K
    def idx(c):                               # cell number -> basis index or -1
        r=np.where(c<gap,c,c-1); r=np.where((c==gap)|(c<0)|(c>=ncell),-1,r); return r
    # tau_s f(x)=f(x-s): <e_i,tau_s e_j> = int_{I_i cap (I_j+s)} |x|^-1/2 |x-s|^-1/2 dx / h
    bp=np.unique(np.concatenate([pts,pts+s,[0.0,s]])); mid=0.5*(bp[1:]+bp[:-1])
    ci=idx(np.searchsorted(pts,mid,side='right')-1); cj=idx(np.searchsorted(pts,mid-s,side='right')-1)
    a,b=bp[:-1],bp[1:]
    def G(x,m):
        r=np.empty_like(x)
        A=m>s; B=(m>0)&(m<=s); C=m<=0
        r[A]=2*np.log(np.sqrt(np.maximum(x[A],0))+np.sqrt(np.maximum(x[A]-s,0)))
        r[B]=2*np.arcsin(np.sqrt(np.clip(x[B]/s,0,1)))
        r[C]=-2*np.log(np.sqrt(np.maximum(-x[C],0))+np.sqrt(np.maximum(s-x[C],0)))
        return r
    val=(G(b,mid)-G(a,mid))/h
    ok=(ci>=0)&(cj>=0)
    N=4*K
    return sp.csr_matrix((val[ok],(ci[ok],cj[ok])),shape=(N,N)),N
def q0(s,p,h,L):
    Ts,N=build(s,h,L)
    J=np.arange(N)
    # index i <-> x ; J: x->-1/x maps the i-th interval (sorted) of negative side to positive side in the same order
    perm=np.concatenate([np.arange(N//2,N),np.arange(0,N//2)])
    M=(1-p)*sp.identity(N,format='csr')+p*Ts
    MT=M.T.tocsr()
    def mv(x): 
        x=x.ravel(); y=M@x; y=y[perm]; y=M@y; y=MT@y; y=y[perm]; return MT@y
    # (perm is an involution: J is symmetric up to sign)
    A=LinearOperator((N,N),matvec=mv,dtype=float)
    w=eigsh(A,k=1,which='LA',tol=1e-9,maxiter=3000,return_eigenvectors=False)
    return np.sqrt(w[0]),N
if __name__=="__main__":
    for s,p in [(0.3,.5),(1,.5),(2,.5),(5,.5),(20,.5),(1000.,.5),(1,.1),(2,.1)]:
        r=[]
        for h,L in [(0.05,20),(0.02,20),(0.01,20),(0.01,40),(0.005,40)]:
            t=time.time(); q,N=q0(s,p,h,L); r.append("%.6f"%q)
        print("s=%g p=%g"%(s,p)," ".join(r),flush=True)
