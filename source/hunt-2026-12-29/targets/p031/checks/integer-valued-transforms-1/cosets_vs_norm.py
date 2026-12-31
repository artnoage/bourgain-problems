# all subsets Lambda of [0,N): minimal number s of signed cosets representing 1_Lambda on [0,N), and the norm of 1_Lambda (numerical, grid).
# Theorem A(i) with D=2 predicts: for fixed M only boundedly many cosets are needed, uniformly in N.
import numpy as np, itertools, sys, time
import cvxpy as cp, warnings
warnings.filterwarnings("ignore")
def norms_all(N,G):
    n=np.arange(N); th=2*np.pi*np.outer(np.arange(G),n)/G; C,S=np.cos(th),np.sin(th)
    cr=cp.Variable(N); ci=cp.Variable(N); f=cp.Parameter(N)
    pr=cp.Problem(cp.Maximize(f@cr),[cp.norm(cp.vstack([C@cr-S@ci,S@cr+C@ci]),2,axis=0)<=1])
    out={}
    for mask in range(1,2**N):
        v=np.array([(mask>>i)&1 for i in range(N)],float)
        if mask%2==0: continue           # translation inside the window is not an isometry of the window, keep min element 0 only
        f.value=v; pr.solve(solver=cp.CLARABEL); out[mask]=pr.value
    return out
def ncos(N):
    base=5**np.arange(N,dtype=object)
    vecs=set()
    for q in range(1,N):
        for a in range(q):
            v=tuple(1 if (i%q)==a else 0 for i in range(N)); 
            if any(v): vecs.add(v)
    for i in range(N): vecs.add(tuple(1 if j==i else 0 for j in range(N)))
    S1=set(vecs)|{tuple(-x for x in v) for v in vecs}
    A1=np.array(sorted(S1),dtype=np.int8)
    S2=np.unique((A1[:,None,:]+A1[None,:,:]).reshape(-1,N),axis=0)
    enc=lambda A:(A.astype(np.int64)+8)@(np.int64(17)**np.arange(N))
    e1=np.unique(enc(A1)); e2=np.unique(enc(S2))
    T={m:np.array([(m>>i)&1 for i in range(N)],np.int64) for m in range(1,2**N,2)}
    res={}
    for m,t in T.items():
        if np.isin(enc(t[None])[0],e1): res[m]=1; continue
        if np.isin(enc(t[None])[0],e2): res[m]=2; continue
        d=t[None]-A1
        if np.isin(enc(d),e2).any(): res[m]=3; continue
        d=t[None]-S2
        if np.isin(enc(d),e2).any(): res[m]=4; continue
        res[m]=5     # at least 5
    return res
for N in (6,8,9,10,11):
    t0=time.time(); s=ncos(N); nr=norms_all(N,5*N)
    row=[]
    for k in (1,2,3,4,5):
        L=[(nr[m],m) for m in s if s[m]==k]
        if L:
            v,m=min(L); row.append(f"s{'>=' if k==5 else '='}{k}: min norm {v:.3f} at {[i for i in range(N) if (m>>i)&1]}")
    print(f"N={N} ({time.time()-t0:.0f}s)  "+" | ".join(row),flush=True)
