# Test of Theorem A(a), (1.3), Lemma 3: sigma_min of S=(phi_i(x)^2) and smallest |eigenvalue| of L
import numpy as np, scipy.sparse as sps, scipy.sparse.linalg as spla, sys, os
from multiprocessing import Pool
os.environ["OMP_NUM_THREADS"]="1"
def sample(dist,N,rng):
    if dist=="unif": return rng.random(N)
    if dist=="unif_small": return 0.2*rng.random(N)
    if dist=="cantor":
        # digits 0/2 base 3, 34 digits, alpha=log2/log3
        d=rng.integers(0,2,size=(N,34))*2
        return (d*3.0**(-np.arange(1,35))).sum(axis=1)
    if dist=="cauchy": return rng.standard_cauchy(N)
    if dist=="exp_scaled": # non identical, unbounded variances
        return np.exp(rng.uniform(0,6,size=N))*rng.random(N)*1.0 + rng.random(N)
    raise ValueError
def Lsparse(V,b):
    N=len(V)
    bb=np.zeros(N+1); bb[1:N]=b
    xs=[];ys=[]
    X,Y=np.tril_indices(N,-1)  # X>Y zero based
    idx=-np.ones((N+2,N+2),dtype=np.int64)
    idx[X+1,Y+1]=np.arange(len(X))
    x=X+1;y=Y+1
    n=len(X)
    rows=[np.arange(n)];cols=[np.arange(n)];vals=[V[X]-V[Y]]
    for (dx,dy,c) in ((1,0,bb[x]),(-1,0,bb[x-1]),(0,1,-bb[y]),(0,-1,-bb[y-1])):
        q=idx[x+dx,y+dy]; m=q>=0
        rows.append(np.arange(n)[m]);cols.append(q[m]);vals.append(c[m])
    return sps.csc_matrix((np.concatenate(vals),(np.concatenate(rows),np.concatenate(cols))),shape=(n,n))
def one(args):
    dist,N,seed,wantL=args
    rng=np.random.default_rng(seed)
    V=sample(dist,N,rng); b=np.ones(N-1)
    J=np.diag(V)+np.diag(b,1)+np.diag(b,-1)
    E,P=np.linalg.eigh(J)
    S=P**2
    U,sv,Wt=np.linalg.svd(S)
    sm=sv[-1]; c=Wt[-1]
    a=S@c
    supn=np.abs(a).max()
    out=[sm,supn]
    if wantL:
        L=Lsparse(V,b)
        if L.shape[0]<600:
            ev=np.linalg.eigvalsh(L.toarray()); lam=np.abs(ev).min()
        else:
            lu=spla.splu(L)
            op=spla.LinearOperator(L.shape,matvec=lu.solve,dtype=float)
            v0=rng.standard_normal(L.shape[0])
            w=spla.eigsh(op,k=1,which='LM',v0=v0,return_eigenvectors=False,tol=1e-6)
            lam=1/abs(w[0])
        out.append(lam)
        # check (1.3) for the minimising singular vector
        rhs=np.sqrt(N)*(1+3/lam)*supn
        out.append(rhs)   # must be >= |c|_2=1
    return out
if __name__=="__main__":
    with Pool(8) as p:
        for dist in ["unif","unif_small","cantor","cauchy","exp_scaled"]:
            for N,M in ((10,400),(25,400),(50,200),(100,120),(200,48)):
                r=np.array(p.map(one,[(dist,N,1000*N+k,True) for k in range(M)]))
                sm,sup,lam,rhs=r.T
                print("%-11s N=%4d M=%4d  sigma_min(S): med %.2e min %.2e | dist(0,spec L): med %.2e min %.2e | N*med(sig) %.3f  N^2*med(lam) %.3f | min rhs(1.3) %.2f"%(dist,N,M,np.median(sm),sm.min(),np.median(lam),lam.min(),N*np.median(sm),N*N*np.median(lam),rhs.min()),flush=True)
