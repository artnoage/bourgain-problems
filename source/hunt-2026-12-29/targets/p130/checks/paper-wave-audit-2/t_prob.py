"""Monte Carlo illustration (no proof) of Lemma 6.2 / Lemma 7.2(b): random boxes, random indices k' with at most two high letters.
Prints max over the tests of (empirical probability)/(bound of Lemma 6.2 with the true minimal derivative) and
max of (bound derivative)/(true derivative)."""
import numpy as np
rng=np.random.default_rng(3)
N=14; big=60; rs=1/2560
def lam(V):                                 # V: (samples,N) -> lambda_j, j<=N ; W_{jl}=v_{(j+l)/2}-v_{|j-l|/2}
    S=V.shape[0]; W=np.zeros((S,big,big)); j=np.arange(1,big+1)
    jj,ll=np.meshgrid(j,j,indexing='ij'); even=((jj+ll)%2==0)
    p=(jj+ll)//2; m=np.abs(jj-ll)//2
    VV=np.zeros((S,big+1)); VV[:,1:N+1]=V
    W=np.where(even,np.where(p<=big,VV[:,np.minimum(p,big)],0)-np.where(m>0,VV[:,m],0),0)
    W=W+np.diag(j.astype(float)**2)[None]
    return np.sqrt(np.linalg.eigvalsh(W)[:,:N])
worst=0; worstd=0
for trial in range(40):
    kap=rng.uniform(.2,1,N)*np.arange(1,N+1)**-rng.uniform(0,2.); kap*=rs/kap.sum()
    nJ=rng.integers(1,7); m=rng.integers(0,4); half=kap*2.0**-m
    cen=(kap-half)*rng.uniform(-1,1,N)
    k=np.zeros(N,int); S=rng.choice(nJ,size=rng.integers(1,nJ+1),replace=False); k[S]=rng.integers(1,6,len(S))*rng.choice([-1,1],len(S))
    for b in rng.integers(nJ,N,size=2): k[b]+=rng.choice([-1,1])
    d=np.where(np.arange(N)<nJ,np.sign(k),0)
    V=cen+half*rng.uniform(-1,1,(4000,N)); L=lam(V); f=L@k
    h=1e-3*rs; der=(lam(V[:200]+h*d)@k-lam(V[:200]-h*d)@k)/(2*h)
    lb=5/16/L[:, S.min()].max()             # lower bound of the proof with i_0 = min S
    worstd=max(worstd,lb/der.min())
    beta=lb
    for u in np.array([.02,.05,.1])*f.std():
        for c in np.quantile(f,[.3,.5,.7]):
            emp=np.mean(np.abs(f-c)<=u); bd=sum(u/(half[i]*beta) for i in S)
            worst=max(worst,emp/bd)
print('max empirical/bound = %.3f   max (lower bound)/(true derivative) = %.3f  (both must be <= 1)'%(worst,worstd))
# Step 2b: |omega_b-omega_j-(b-j)|<=1/(50 j)
V=kap*rng.uniform(-1,1,(200,N)); L=lam(V); j=np.arange(1,N+1)
print('max j|lambda_j-j| = %.2e (bound 1/160 = %.2e)'%((np.abs(L-j)*j).max(),1/160))
