# Lemma 4.2(a), second bound, in a 2-d label model: parents = squares with k x k children, A'=(0,j1), A''=(k-1,j2).
# slab {|D.g-b|<=C* R}, D close to e_1.   ratio = max over slabs, layers of  sum m(A)/omega
import numpy as np, math
rng=np.random.default_rng(3)
def gen(depth,k,kind):
    m=np.ones((1,1)); lev=[m]
    for d in range(depth):
        n=m.shape[0]
        if kind=='dir': w=rng.dirichlet(np.full(k*k,0.15),size=(n,n)).reshape(n,n,k,k)
        elif kind=='two':   # all mass in A',A'' with random split
            w=np.zeros((n,n,k,k)); t=rng.uniform(0,1,size=(n,n)); w[:,:,0,1]=t; w[:,:,k-1,2]=1-t
        elif kind=='mix':
            w=rng.dirichlet(np.full(k*k,0.3),size=(n,n)).reshape(n,n,k,k)*0.3; t=rng.beta(.3,.3,size=(n,n)); w[:,:,0,1]+=0.7*t; w[:,:,k-1,2]+=0.7*(1-t)
        elif kind=='col':   # A',A'' small, rest in one column
            w=np.zeros((n,n,k,k)); e=rng.uniform(0,1.0/(d+1),size=(n,n)); w[:,:,0,1]=1-e; w[:,:,k-1,2]=e/2; w[:,:,0,3]=e/2
        M=(m[:,:,None,None]*w).transpose(0,2,1,3).reshape(n*k,n*k); lev.append(M); m=M
    return lev
def run(depth,k,kind,D2):
    lev=gen(depth,k,kind); Q=np.ones((1,1)); best=0
    for d in range(depth):
        n=lev[d].shape[0]; M=lev[d]; side=k**(-d)
        ch=lev[d+1].reshape(n,k,n,k).transpose(0,2,1,3)
        a=ch[:,:,0,1]; b=ch[:,:,k-1,2]; ok=np.maximum(a,b)>0
        lay=np.where(Q>0,np.floor(-np.log2(np.where(Q>0,Q,1))+1e-12),60).astype(int)
        # slabs: position of the cell centre in direction D, binned with width 2*side, two shifts
        X=(np.arange(n)+.5)*side; pos=X[:,None]+D2*X[None,:]
        for sh in (0,1.0):
            bi=np.floor(pos/(2*side)+sh/2).astype(int); bi-=bi.min()
            sel=ok&(Q>0)
            key=bi[sel]*61+np.minimum(lay[sel],60)
            s=np.bincount(key,weights=M[sel]); idx=np.nonzero(s)[0]
            if len(idx): best=max(best,(s[idx]*2.0**(idx%61)).max())
        tot=a+b; x1=np.where(tot>0,a/np.where(tot>0,tot,1),1)
        f=np.ones((n,n,k,k)); f[:,:,0,1]=np.where(ok,x1,1); f[:,:,k-1,2]=np.where(ok,1-x1,1)
        Q=(Q[:,:,None,None]*f).transpose(0,2,1,3).reshape(n*k,n*k)
    return best
for kind in ('dir','two','mix','col'):
    print(kind,[ (dep,round(max(run(dep,4,kind,D2) for D2 in (0,0.05,-0.1) for _ in range(3)),2)) for dep in (2,3,4,5)])
