import numpy as np, scipy.sparse as sps, scipy.sparse.linalg as sla, sys, time
sys.stdout.reconfigure(line_buffering=True)
from strip import build,loc
from lyap import lyap,dv
gold=(np.sqrt(5)-1)/2
v=lambda t:np.cos(2*np.pi*t)
def near(H,E,m=40,seed=0):
    """Lanczos with full reorthogonalization for (H-E)^{-1}; returns converged Ritz pairs nearest E"""
    n=H.shape[0]; lu=sla.splu((H-E*sps.identity(n)).tocsc())
    rng=np.random.default_rng(seed); q=rng.normal(size=n); q/=np.linalg.norm(q)
    Q=[q];al=[];be=[]
    for k in range(m):
        z=lu.solve(Q[-1]); a=Q[-1]@z; al.append(a)
        z=z-a*Q[-1]-(be[-1]*Q[-2] if be else 0)
        QQ=np.array(Q); z-=QQ.T@(QQ@z); z-=QQ.T@(QQ@z)
        b=np.linalg.norm(z); be.append(b)
        if b<1e-14: break
        Q.append(z/b)
    k=len(al); Tm=np.diag(al)+np.diag(be[:k-1],1)+np.diag(be[:k-1],-1)
    th,Y=np.linalg.eigh(Tm); o=np.argsort(-abs(th))[:4]
    out=[]
    QQ=np.array(Q[:k]).T
    for i in o:
        x=QQ@Y[:,i]; x/=np.linalg.norm(x); w=x@(H@x); r=np.linalg.norm(H@x-w*x)
        out.append((w,x,r))
    return out
