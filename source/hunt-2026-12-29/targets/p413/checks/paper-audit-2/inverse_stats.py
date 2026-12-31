# Statistics of the inverse of H_Q(xi)-E-i*lam*W, W = 1 on the boundary layer |n|=N, for random real xi close to a type I crossing.
import numpy as np, sys
from crossing_count import h,phi,v,om
import scipy.linalg as la
rng=np.random.default_rng(1)
def dense(xi,E,N,lam,u,layer=1):
    n=np.arange(-N,N+1); m=2*N+1; y0=(0.5-phi)/2
    D=lam*(v(y0+xi+n*om)[:,None]+v(y0+phi+xi+n*om)[None,:])
    if u: D[np.arange(m),np.arange(m)]+=u
    T=np.diag(np.ones(2*N),1)+np.diag(np.ones(2*N),-1)
    A=(np.kron(T,np.eye(m))+np.kron(np.eye(m),T)+np.diag(D.ravel())).astype(complex)
    W=(np.maximum(np.abs(n)[:,None],np.abs(n)[None,:])>N-layer).ravel()
    A[np.arange(m*m),np.arange(m*m)]-=E+1j*lam*W
    return A
def stats(G,N):
    m=2*N+1; n=np.arange(-N,N+1)
    P=np.stack(np.meshgrid(n,n,indexing='ij'),-1).reshape(-1,2)
    d=np.maximum(np.abs(P[:,0][:,None]-P[:,0][None,:]),np.abs(P[:,1][:,None]-P[:,1][None,:]))
    M=d>=N/2
    r=(-np.log(np.abs(G[M])+1e-300)/d[M]).min()
    return np.linalg.norm(G,2),r
lam=float(sys.argv[1]); N=int(sys.argv[2]); u=float(sys.argv[3]); E=float(sys.argv[4]); K=int(sys.argv[5]); r=float(sys.argv[6])
nn=[];rr=[]
for k in range(K):
    xi=rng.uniform(-r,r)
    G=la.inv(dense(xi,E,N,lam,u),overwrite_a=True)
    a,b=stats(G,N); nn.append(a); rr.append(b)
nn=np.array(nn); rr=np.array(rr)
y0=(0.5-phi)/2; dx=1e-6
b=(np.linalg.eigvalsh(h(y0+dx,N,lam))-np.linalg.eigvalsh(h(y0-dx,N,lam)))/dx
print(f"lam={lam:g} N={N} u={u:g} E={E:g} |xi|<{r:g}, {K} samples: log10||G|| quantiles 10,50,90,max: "+", ".join(f"{q:.2f}" for q in np.log10(np.quantile(nn,[.1,.5,.9,1]))))
print("   P(||G||>T), T=1e2,1e3,1e4,1e5,1e6: ",[round(float(np.mean(nn>T)),3) for T in (1e2,1e3,1e4,1e5,1e6)]," union bound sum_a 1/(T|b_a| r):",[round(float(np.sum(1/(T*np.abs(b)*r))),3) for T in (1e2,1e3,1e4,1e5,1e6)])
print("   decay rate min_{|m-n|>=N/2} -log|G(m,n)|/|m-n| quantiles 0,10,50,90:",[round(float(x),2) for x in np.quantile(rr,[0,.1,.5,.9])]," log(lam)/4=",round(np.log(lam)/4,3)," log(lam)=",round(np.log(lam),3),flush=True)
