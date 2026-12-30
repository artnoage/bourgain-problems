"""min over 0<|k|_1<=m of |sum k_i E_i| and |sum k_i E_i^{1/2}| for small boxes, compared with log N(N,m).
   Numerical evidence only."""
import numpy as np, itertools, math
rng=np.random.default_rng(7)
def vectors(N,m):
    # all k in Z^N with 0<|k|_1<=m, up to sign
    out=[]
    def rec(i,left,cur):
        if i==N:
            if any(cur): out.append(tuple(cur))
            return
        for v in range(-left,left+1): rec(i+1,left-abs(v),cur+[v])
    rec(0,m,[])
    K=np.array(out,dtype=np.int64)
    # keep one of +-k
    nz=(K!=0).argmax(axis=1); s=K[np.arange(len(K)),nz]
    return K[s>0]
def cantor(size,depth=40):
    d=rng.integers(0,2,size=(*size,depth)); w=2.0/3.0**np.arange(1,depth+1); return (d*w).sum(-1)
dists={
 'uniform[-3,3]':lambda s:rng.uniform(-3,3,s),
 'gauss':lambda s:2*rng.standard_normal(s),
 'cauchy':lambda s:rng.standard_cauchy(s),
 'cantor*6':lambda s:6*cantor(s),
 'x^-1/2 (alpha=1/2)':lambda s:6*rng.uniform(0,1,s)**2,
}
def run(N,m,S):
    K=vectors(N,m); cnt=2*len(K); lN=math.log(cnt)
    for name,f in dists.items():
        V=f((S,N)); H=np.zeros((S,N,N)); idx=np.arange(N); H[:,idx,idx]=V; H[:,idx[:-1],idx[1:]]=1; H[:,idx[1:],idx[:-1]]=1
        E=np.linalg.eigvalsh(H)
        mn=np.abs(E@K.T).min(axis=1)
        x=np.log(1/np.maximum(mn,1e-300))/lN
        line=f'N={N} m={m} #k={cnt} {name:20s} E: median {np.median(x):.2f} 99% {np.quantile(x,.99):.2f} max {x.max():.2f}'
        if name in('uniform[-3,3]','cantor*6','x^-1/2 (alpha=1/2)'):
            W=V-V.min()*0
            W=(f((S,N))); lo={'uniform[-3,3]':-3}.get(name,0); W=W-lo+2.5
            H[:,idx,idx]=W; E2=np.linalg.eigvalsh(H); assert E2.min()>0
            mn=np.abs(np.sqrt(E2)@K.T).min(axis=1); y=np.log(1/np.maximum(mn,1e-300))/lN
            line+=f' | sqrt(E): median {np.median(y):.2f} 99% {np.quantile(y,.99):.2f} max {y.max():.2f}'
        print(line)
for N,m,S in ((3,4,4000),(3,8,2000),(5,4,2000),(5,6,1000),(7,4,1000),(7,5,400),(9,4,400)):
    run(N,m,S)
# two values (point masses): exact resonances
N,m=7,4
K=vectors(N,m); S=300
V=rng.integers(0,2,(S,N))*2.0
H=np.zeros((S,N,N)); idx=np.arange(N); H[:,idx,idx]=V; H[:,idx[:-1],idx[1:]]=1; H[:,idx[1:],idx[:-1]]=1
E=np.linalg.eigvalsh(H); mn=np.abs(E@K.T).min(axis=1)
print('Bernoulli {0,2}: fraction of samples with min<1e-12:',(mn<1e-12).mean())
