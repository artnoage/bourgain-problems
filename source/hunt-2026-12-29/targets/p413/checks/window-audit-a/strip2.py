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
lam=float(sys.argv[1]) if len(sys.argv)>1 else 10.
us=[float(a) for a in sys.argv[2].split(',')] if len(sys.argv)>2 else [2.5,3.0]
T=int(sys.argv[3]) if len(sys.argv)>3 else 1200
W=int(sys.argv[4]) if len(sys.argv)>4 else 5
om=gold;th=0.1234
for u in us:
    H,arr=build(v,lam,{0:u},0.0,om,th,W,T)
    thr=2*u/np.sin(np.pi*om)**2
    print("u=",u,"lambda=",lam,"T=",T,"W=",W," sites",H.shape[0]," lambda r_omega=",round(thr,3))
    for ratio in (-3,-1.5,-0.5,-0.1,0.1,0.3,0.5,0.8,0.95,1.1,1.3,1.6,2,3):
        E=lam*u+ratio*thr/lam
        t0=time.time()
        res=[r for r in near(H,E) if r[2]<1e-7]
        res.sort(key=lambda r:abs(r[0]-E))
        for w,x,r in res[:2]:
            c,ipr,k=loc(x,arr,T)
            s=(w-lam*u)*lam
            L=lyap(v,dv,(0,u,0),s,0.0,om,N=3000,nph=32)[0]
            print("  target s/thr=%5.2f  eigenvalue s/thr=%7.3f resid %.1e  participation(n1+n2)=%8.1f  decay per index=%7.4f  Lyap(27.1)=%7.4f"%(ratio,s/thr,r,ipr,2*k,L))
