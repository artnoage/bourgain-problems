# Importance sampling near the degenerate set of the unit square: V1-V3, V2-V4 uniform in [-D,D], D=20/W, other sites free (box 5x5).
# f for the four eigenvectors with the largest weight on the square, all three pairings a+b-c-d; law of the smallest |f| and joint law with the gradient
import os
os.environ["OMP_NUM_THREADS"]="1"
import numpy as np, multiprocessing as mp
from sq_box import lap
n=5; T=lap(n); c=2
sq=[c*n+c,c*n+c+1,(c+1)*n+c+1,(c+1)*n+c]
def work(a):
    seed,W,M=a
    rng=np.random.default_rng(seed); D=20/W
    V=rng.uniform(0,W,(M,n*n))
    V[:,sq[2]]=np.clip(V[:,sq[0]]+rng.uniform(-D,D,M),0,W); V[:,sq[3]]=np.clip(V[:,sq[1]]+rng.uniform(-D,D,M),0,W)
    H=np.repeat(T[None],M,0).copy(); idx=np.arange(n*n); H[:,idx,idx]+=V
    E,Q=np.linalg.eigh(H)
    P=Q**2
    w=P[:,sq,:].sum(axis=1); k=np.argsort(-w,axis=1)[:,:4]
    good=np.take_along_axis(w,k,1).min(axis=1)>0.6
    e=np.take_along_axis(E,k,1); p=np.take_along_axis(P,k[:,None,:],2)
    res=[]
    for s in ((1,1,-1,-1),(1,-1,1,-1),(1,-1,-1,1)):
        s=np.array(s); f=np.abs(e@s); g=np.abs(p@s).max(axis=1); res.append((f,g))
    f=np.stack([r[0] for r in res],1); g=np.stack([r[1] for r in res],1)
    j=f.argmin(axis=1); r=np.arange(M)
    return np.stack([f[r,j][good],g[r,j][good]],1), g[good].min(axis=1)
if __name__=="__main__":
    with mp.Pool(8) as P:
        for W in (20.,40.,150.):
            out=P.map(work,[(50+k,W,5000) for k in range(400)])
            R=np.concatenate([o[0] for o in out]); G=np.concatenate([o[1] for o in out])
            print("W=%g  samples used %d;  weight of the region (2D/W)^2 ~ %.1e"%(W,len(R),(2*20/W/W)**2))
            print("   P(|f|<=eta):       "+"  ".join("1e-%d:%.2e"%(e,(R[:,0]<=10.0**-e).mean()) for e in range(1,9)))
            print("   P(max|grad f|<=z): "+"  ".join("%g:%.2e"%(z,(G<=z).mean()) for z in (0.3,0.1,0.03,0.01,0.003,0.001,0.0003)))
