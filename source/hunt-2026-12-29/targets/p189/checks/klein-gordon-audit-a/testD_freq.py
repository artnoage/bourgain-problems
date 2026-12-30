# Test D: smallest |sum k_i omega_i| over 0<|k|_1<=m for random boxes, separated by (|k^+|,|k^-|) (so by sum k_i), D=1 and D=2,
# centres with |x_i-b|<=R/2 as in Proposition 1. Laws: uniform, Cantor, two-valued. Double precision (absolute error of omega about 1e-15).
import numpy as np, itertools, sys, time
rng=np.random.default_rng(2024)
def Hbox(D,R,V):
    n=2*R+1; N=n**D
    if D==1: return np.diag(V)+np.diag(np.ones(n-1),1)+np.diag(np.ones(n-1),-1), np.arange(-R,R+1)[:,None]
    T=np.diag(np.ones(n-1),1)+np.diag(np.ones(n-1),-1); I=np.eye(n)
    H=np.kron(T,I)+np.kron(I,T)+np.diag(V)
    g=np.arange(-R,R+1); X=np.stack(np.meshgrid(g,g,indexing='ij'),-1).reshape(-1,2); return H,X
def sample(law,N,a,b):
    if law=='unif': return rng.uniform(a,b,N)
    if law=='two': return rng.choice([a,b],N)
    if law=='cantor':
        t=np.zeros(N)
        for i in range(1,40): t+=2*rng.integers(0,2,N)/3.0**i
        return a+(b-a)*t
def sums(w,j):
    # sorted sums of multisets of size j with a hash of the multiset
    n=len(w)
    if j==1: return w.copy()
    idx=np.array(list(itertools.combinations_with_replacement(range(n),j))); return w[idx].sum(1)
def mins(w):
    w=np.sort(w); out={}
    S={1:w,2:np.sort(sums(w,2)),3:np.sort(sums(w,3))}
    out[(1,1)]=np.min(np.diff(S[1])); out[(2,2)]=np.min(np.diff(S[2])); out[(3,3)]=np.min(np.diff(S[3]))
    def cross(A,B):
        i=np.clip(np.searchsorted(A,B),1,len(A)-1); return min(np.min(np.abs(A[i]-B)),np.min(np.abs(A[i-1]-B)))
    out[(2,1)]=cross(S[2],S[1]); out[(3,1)]=cross(S[3],S[1])
    # (3,2) has sum k=1; common elements give (2,1),(1,0): allowed, since k!=0
    out[(3,2)]=cross(S[3],S[2])
    return out
def experiment(D,R,law,a,b,rep):
    acc={}
    ncount=[]
    for _ in range(rep):
        N=(2*R+1)**D; H,X=Hbox(D,R,sample(law,N,a,b)); E,U=np.linalg.eigh(H); assert E[0]>0
        c=X[np.argmax(np.abs(U),axis=0)]; w=np.sqrt(E[np.max(np.abs(c),axis=1)<=R/2]); ncount.append(len(w))
        for k,v in mins(w).items(): acc.setdefault(k,[]).append(v)
    n=np.mean(ncount); print("D=%d R=%d law=%s [%g,%g] boxes=%d mean number of modes with centre in the half box: %.1f"%(D,R,law,a,b,rep,n))
    for k in sorted(acc):
        v=np.array(acc[k]); m=sum(k)
        print("   (|k+|,|k-|)=%s sum k=%d: min over boxes %.2e, 5%% quantile %.2e, median %.2e ; median*n^m=%.3g ; fraction below 1e-12: %.3f"%(k,k[0]-k[1],v.min(),np.quantile(v,.05),np.median(v),np.median(v)*n**m,(v<1e-12).mean()))
    sys.stdout.flush()
t=time.time()
c0=0.5
experiment(1,20,'unif',2+c0,12,200); experiment(1,40,'unif',2+c0,12,200)
experiment(1,40,'cantor',2+c0,12,200)
experiment(1,20,'two',2+c0,6,200); experiment(1,40,'two',2+c0,6,200); experiment(1,80,'two',2+c0,6,60)
experiment(2,3,'unif',4+c0,40,200); experiment(2,4,'unif',4+c0,60,100)
print("time %.1f"%(time.time()-t))
