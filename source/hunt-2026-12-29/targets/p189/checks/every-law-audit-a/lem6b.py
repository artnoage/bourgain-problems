# span of {R_w : |w|=h}, and functionals f -> f(A_l(w)^T xi, A_l'(w)^T xi') : smallest singular values against gamma
import numpy as np, itertools
def rho(G):
    # q(G^T zeta): columns images of z1^2, z1 z2, z2^2
    a,b,c,d=G[0,0],G[1,0],G[0,1],G[1,1]   # G^T = [[a,b],[c,d]] : Z1=a z1+b z2, Z2=c z1+d z2
    return np.array([[a*a,a*c,c*c],[2*a*b,a*d+b*c,2*c*d],[b*b,b*d,d*d]])
A=lambda e,v: np.array([[e-v,-1.],[1.,0.]])
def words(l,lp,a,b,h):
    Rs=[np.kron(rho(A(l,v)),rho(A(lp,v))) for v in (a,b)]
    S=[np.eye(9)]
    for _ in range(h): S=[R@M for R in Rs for M in S]
    return np.array([s.reshape(81) for s in S])
def smin(M):
    # normalise rows (words may be large)
    s=np.linalg.svd(M,compute_uv=False); return s
print("rank of span{R_w:|w|=h}, l=0.3,l'=1.1,a=0,b=1:",[ (h,np.linalg.matrix_rank(words(.3,1.1,0,1,h),tol=1e-9*np.linalg.norm(words(.3,1.1,0,1,h),2))) for h in range(0,12)])
print("rank for l=l'=0.3:",[ (h,np.linalg.matrix_rank(words(.3,.3,0,1,h),tol=1e-9*np.linalg.norm(words(.3,.3,0,1,h),2))) for h in range(0,12)])
rng=np.random.default_rng(0)
for h in (9,11):
    prev=None
    for g in (1e-1,3e-2,1e-2,3e-3,1e-3):
        s=smin(words(.3,.3+g,0,1,h))
        s81=s[80]
        # functionals at (xi,xi') : rows of evaluation at (A^T xi, A'^T xi')
        w9=np.inf
        for _ in range(60):
            t,tp=rng.uniform(0,np.pi,2); 
            if _<20: tp=t+rng.normal()*g    # nearly equal directions are the worst case
            m=lambda t:np.array([np.cos(t)**2,np.cos(t)*np.sin(t),np.sin(t)**2])
            ev=np.kron(m(t),m(tp))
            W=words(.3,.3+g,0,1,h).reshape(-1,9,9)
            rows=np.einsum('i,wij->wj',ev,W)
            w9=min(w9,np.linalg.svd(rows,compute_uv=False)[-1])
        print("h=%d gamma=%.0e  sigma_81=%.3e  local exponent %s ;  min over (xi,xi') sigma_9=%.3e  exponent %s"%(h,g,s81,"" if prev is None else "%.2f"%(np.log(prev[0]/s81)/np.log(prev[2]/g)),w9,"" if prev is None else "%.2f"%(np.log(prev[1]/w9)/np.log(prev[2]/g))))
        prev=(s81,w9,g)
