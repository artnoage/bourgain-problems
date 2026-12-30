# Small-box illustration of (11), Step 2 (labels) and Step 4 (transfer of eigenvalues), d = 1,2
import os
os.environ["OMP_NUM_THREADS"]="1"
import numpy as np, itertools, sys, multiprocessing as mp
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching
def sites(d,N): return np.array(list(itertools.product(range(-N,N+1),repeat=d)))
def hop(X):
    D=np.abs(X[:,None,:]-X[None,:,:]).sum(axis=2)
    return (D==1).astype(float)
def work(a):
    seed,d,N,W,M=a
    rng=np.random.default_rng(seed); X=sites(d,N); T=hop(X); n=len(X)
    Dm=np.abs(X[:,None,:]-X[None,:,:]).max(axis=2)
    mu=0.5*np.log(W/(32*d*d))
    acc=np.zeros((n,n)); rho=[]; same=[]; bad=[]; tr=[]
    for s in range(M):
        H=np.diag(rng.uniform(0,W,n))+T
        E,Q=np.linalg.eigh(H); A=np.abs(Q)
        acc+=A@A.T
        xb=A.argmax(axis=0)
        same.append(np.bincount(xb,minlength=n).max())
        for r in range(0,2*N+1):
            G=csr_matrix((Dm[:,xb]<=r).astype(int))     # rows j, columns n
            m=maximum_bipartite_matching(G,perm_type='column')
            if (m>=0).all(): break
        rho.append(r); nj=m   # nj[j]= index of the eigenvector with label j
        # defect sums
        bad.append([ (Q**2)[Dm[:,xb]>r0].sum() for r0 in range(0,4)])
        # Step 4: random l, pattern (1,1,-1,-1), clustered support
        for q in range(4):
            j=rng.integers(n); near=np.where(Dm[j]<=2)[0]
            if len(near)<4: continue
            S=rng.choice(near,4,replace=False); l=np.array([1,1,-1,-1])
            R=Dm[np.ix_(S,S)].max(); xj=xb[nj[S[0]]]
            for k in (1,2,3):
                B=np.where(Dm[xj]<=R+k)[0]
                if len(B)==n: continue
                HB=H[np.ix_(B,B)]; EB,PB=np.linalg.eigh(HB)
                phi=Q[:,nj[S]]; lam=E[nj[S]]
                out=np.setdiff1d(np.arange(n),B); cut=np.sqrt((phi[out]**2).sum(axis=0))
                res=np.linalg.norm(HB@phi[B]-phi[B]*lam,axis=0)
                eps=max(cut.max(),res.max()); gap=np.diff(EB).min()
                ki=np.abs(EB[:,None]-lam[None,:]).argmin(axis=0)
                hyp = eps<=gap/100
                ok = len(set(ki))==4 and np.abs(EB[ki]-lam).max()<=2*eps+1e-14*W*10
                # second derivation: assignment with |E-lam|<=10 eps exists?
                if eps<0.1:
                    m2=maximum_bipartite_matching(csr_matrix((np.abs(lam[:,None]-EB[None,:])<=10*eps+1e-13*W).astype(int)),perm_type='column')
                    ok2=(m2>=0).all()
                else: ok2=None
                tr.append((k,eps,gap,hyp,ok,ok2,abs(l@lam),abs(l@EB[ki])))
    return acc,rho,same,bad,tr,Dm,mu
if __name__=="__main__":
    with mp.Pool(8) as P:
        for d,N,W,M in ((2,5,150,400),(2,5,945,400),(2,5,6989,400),(2,8,945,100),(1,40,40,400),(1,40,240,400)):
            out=P.map(work,[(10+k,d,N,W,M//8) for k in range(8)])
            acc=sum(o[0] for o in out)/M; Dm=out[0][5]; mu=out[0][6]
            print("d=%d N=%d W=%g mu=%.3f"%(d,N,W,mu))
            print("  (11): max over |x-y|=r of E sum/ (3 exp(-mu r)):",["%.2e"%((acc[Dm==r]).max()/(3*np.exp(-mu*r))) for r in range(0,min(2*N,7)+1)])
            rho=np.concatenate([o[1] for o in out]); same=np.concatenate([o[2] for o in out]); bad=np.concatenate([np.array(o[3]) for o in out])
            print("  labels: smallest radius rho with a perfect matching: max %d, mean %.2f; max number of eigenvectors with the same maximum point: %d; fraction of samples with defect sum<1 for rho=0..3: %s"%(rho.max(),rho.mean(),same.max(),[(bad[:,i]<1).mean() for i in range(4)]))
            # Birkhoff criterion: defect sum <1 at rho => matching at rho
            viol=sum(((bad[:,i]<1)&(rho>i)).sum() for i in range(4)); print("  violations of 'defect sum<1 => labels exist':",viol)
            tr=[t for o in out for t in o[4]]
            for k in (1,2,3):
                tk=[t for t in tr if t[0]==k]
                h=[t for t in tk if t[3]]; e2=[t for t in tk if t[5] is not None]
                print("  transfer, margin %d: %d cases, hypothesis eps<=gap/100 in %d, conclusions true in %d of these; second derivation: injective choice within 10 eps in %d of %d; median eps %.1e"%(k,len(tk),len(h),sum(t[4] for t in h),sum(bool(t[5]) for t in e2),len(e2),np.median([t[1] for t in tk]) if tk else float('nan')))
