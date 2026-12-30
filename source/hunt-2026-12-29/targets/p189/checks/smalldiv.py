# Observation only: distribution of min over 0<|k|_1<=m of |sum k_i E_i| for small boxes.
import numpy as np, itertools
rng=np.random.default_rng(11)
def vectors(n,m):
    out=set()
    def rec(i,left,cur):
        if i==n:
            if any(cur):
                f=next(a for a in cur if a)
                if f>0: out.add(tuple(cur))
            return
        for a in range(-left,left+1): rec(i+1,left-abs(a),cur+[a])
    rec(0,m,[]); return np.array(sorted(out),dtype=float)
for n,m in [(6,2),(6,3),(6,4),(8,4)]:
    K=vectors(n,m); zero=K[K.sum(1)==0]
    N=60000; V=rng.uniform(-1,1,(N,n)); H=np.zeros((N,n,n)); i=np.arange(n); H[:,i,i]=V; H[:,i[:-1],i[1:]]=1; H[:,i[1:],i[:-1]]=1
    E=np.linalg.eigvalsh(H)
    mn=np.concatenate([np.abs(e@K.T).min(1) for e in np.array_split(E,60)]); mz=np.concatenate([np.abs(e@zero.T).min(1) for e in np.array_split(E,60)])
    print('n=%d m=%d #k=%d'%(n,m,len(K)),' P(min<=kappa), all k:',['%.0e:%.4f'%(k,(mn<=k).mean()) for k in (1e-2,1e-3,1e-4)],' sum-zero k:',['%.0e:%.4f'%(k,(mz<=k).mean()) for k in (1e-2,1e-3,1e-4)])
