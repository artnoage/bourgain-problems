# larger boxes: selected columns of (H_Q(xi)-E-i lam W)^{-1}, norm by inverse iteration, exceptional xi = {||G||>T}
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, sys
from crossing_count import HQ,h,phi
def run(lam,N,u,E,K,r,seed=0):
    rng=np.random.default_rng(seed); m=2*N+1; n=np.arange(-N,N+1)
    W=(np.maximum(np.abs(n)[:,None],np.abs(n)[None,:])==N).astype(float).ravel()
    P=np.stack(np.meshgrid(n,n,indexing='ij'),-1).reshape(-1,2)
    src=[(0,0),(N//2,-N//2),(-N//3,N//3),(N//2,N//2),(0,N//2),(3,-3)]
    nn=[];rr=[]
    for k in range(K):
        xi=rng.uniform(-r,r)
        A=(HQ(xi,N,lam,u)-E*sp.identity(m*m)-1j*lam*sp.diags(W)).tocsc()
        lu=sla.splu(A)
        x=rng.normal(size=m*m)+0j; x/=np.linalg.norm(x)
        for it in range(12):
            y=lu.solve(x); z=lu.solve(y,trans='H'); s=np.linalg.norm(z); x=z/s
        nn.append(np.sqrt(s)); rmin=9
        for p in src:
            e=np.zeros(m*m,complex); e[(p[0]+N)*m+p[1]+N]=1
            g=np.abs(lu.solve(e)); d=np.maximum(np.abs(P[:,0]-p[0]),np.abs(P[:,1]-p[1])); M=d>=N/2
            rmin=min(rmin,(-np.log(g[M]+1e-300)/d[M]).min())
        rr.append(rmin)
    nn=np.array(nn); rr=np.array(rr)
    print(f"lam={lam:g} N={N} u={u:g} E={E:g} |xi|<{r:g} {K} samples: log10||G|| q10,50,90,max: "+", ".join(f"{q:.2f}" for q in np.log10(np.quantile(nn,[.1,.5,.9,1])))+"; decay rate over distances >=N/2, q0,10,50: "+", ".join(f"{q:.2f}" for q in np.quantile(rr,[0,.1,.5])),flush=True)
for lam,N in ((6.,40),(6.,60),(4.,40),(3.,40)):
    for u in (0.,1.,lam/2,2.5*lam):
        for E in (0.,1e-3):
            run(lam,N,u,E,16,1e-3)
