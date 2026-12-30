# local maximisation of the ratio LHS(H)/RHS(H) (signs) by alternating convex programs; arbitrary conditions W_Q
import numpy as np, sys, warnings, time
warnings.filterwarnings('ignore')
from trees import *
def altmax(B,n,rng,iters=12):
    # random start f feasible
    f=B@rng.normal(size=(B.shape[1],n)); f/=np.max(np.linalg.norm(f,axis=1))
    best=0; last=0
    for k in range(iters):
        t,y=best_rep(B,f)
        L,f2=lhs(B,y)
        if L is None: break
        best=max(best,t)
        if L<=last*(1+1e-5): break
        last=L; f=f2/max(1,np.max(np.linalg.norm(f2,axis=1)))
    # verification of the final y
    R=rhs_signs(B,y); 
    return L/R,y
if __name__=='__main__':
    seed=int(sys.argv[1]); rng=np.random.default_rng(seed); t0=time.time()
    res={}
    while time.time()-t0<float(sys.argv[2]):
        kind=rng.choice(['generic','mart','pos','partial','mixed'])
        n=int(rng.choice([3,4])); depth=int(rng.integers(1,4))
        T=random_tree(rng,depth,2,3); W=random_W(rng,T,kind)
        if T.N>40: continue
        B=basis(T,W)
        d=max(min(1+np.log(len(T.ch[q])),1+W[q].shape[1]) for q in T.inner)
        try: r,y=altmax(B,n,rng)
        except Exception as e: continue
        key=(kind,n,depth)
        if r>res.get(key,(0,))[0]: res[key]=(r,d,T.N)
    for k in sorted(res): print(k,'max ratio %.4f'%res[k][0],' sqrt(n)=%.3f'%np.sqrt(k[1]),' d=%.3f nodes=%d'%(res[k][1],res[k][2]))
