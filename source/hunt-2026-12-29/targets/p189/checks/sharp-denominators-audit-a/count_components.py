# Lemma 2: number of components of M_j={v: |g_j(v)|<=s, |g_j'(v)|>=theta} for eigenvalue branches of A+vB and of L(v)
# grid + local slopes from eigenvectors; ordered eigenvalues are the analytic branches for generic (non-crossing) families
import numpy as np
rng=np.random.default_rng(77)
def branches(A,B,v):
    # returns eigenvalues and slopes on the grid v
    M=A[None]+v[:,None,None]*B[None]
    w,U=np.linalg.eigh(M)
    sl=np.einsum('kij,il,klj->kj',U,B,U)
    return w,sl
def comps(mask):
    m=mask.astype(int); return int(m[0]+np.sum((m[1:]-m[:-1])==1))
def Lpencil(N,x,rng,law):
    pts=[(a,b) for a in range(1,N+1) for b in range(1,a)]; idx={p:i for i,p in enumerate(pts)}
    V=law(N); b=np.concatenate([[0],rng.uniform(.3,1.5,N-1)*rng.choice([-1,1],N-1),[0]])
    n=len(pts); A=np.zeros((n,n)); W=np.zeros((n,n))
    for (a,c),i in idx.items():
        A[i,i]=(V[a-1] if a!=x else 0)-(V[c-1] if c!=x else 0)
        W[i,i]=int(a==x)-int(c==x)
        if (a+1,c) in idx: j=idx[(a+1,c)]; A[i,j]=A[j,i]=b[a]
        if (a,c+1) in idx: j=idx[(a,c+1)]; A[i,j]=A[j,i]=-b[c]
    return A,W
print('random symmetric pencils: max number of components for one j, and in total over j; bounds 1+2n+2n(n-1) and 5n^3')
for n in (2,3,4):
    best=0; tot=0
    for t in range(300):
        A=rng.normal(size=(n,n)); A=(A+A.T)/2; B=rng.normal(size=(n,n)); B=(B+B.T)/2
        if t%3==0: B=np.diag(rng.choice([-1.,0,1.],n))
        v=np.linspace(-12,12,6001); w,sl=branches(A,B,v)
        for th in (0.02,0.1,0.4,0.8):
            for s in (0.05,0.3,1.0,3.0):
                c=[comps((abs(w[:,j])<=s)&(abs(sl[:,j])>=th)) for j in range(n)]
                best=max(best,max(c)); tot=max(tot,sum(c))
    print('n=%d  one j: %d (<=%d)   all j: %d (<=%d)'%(n,best,1+2*n+2*n*(n-1),tot,5*n**3),flush=True)
print('the operator L(v), one V_x varied')
for N in (3,4,5,6,7):
    best=0;tot=0;n=N*(N-1)//2
    for t in range(120):
        x=rng.integers(1,N+1); A,W=Lpencil(N,x,rng,lambda N:rng.random(N)*rng.choice([.2,1,4]))
        v=np.linspace(-12,12,4001); w,sl=branches(A,W,v)
        for th in (N**-2.,0.1,0.4,0.8):
            for s in (0.01,0.05,0.3,1.0):
                c=[comps((abs(w[:,j])<=s)&(abs(sl[:,j])>=th)) for j in range(n)]
                best=max(best,max(c)); tot=max(tot,sum(c))
    print('N=%d n=%d  one j: %d (<=%d)   all j: %d (<=%d)'%(N,n,best,1+2*n+2*n*(n-1),tot,5*n**3),flush=True)
