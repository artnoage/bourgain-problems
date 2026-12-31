"""As n5, for F_3: complex p, |p|<=1 and |sigma^|<=delta replaced by inner 24-gons, so all values are again LOWER bounds of
Q(A,S,delta)=max Re int p dsigma.  S=-A (the condition of (T) with Psi={0}) and S=W minus 0 (the condition of (S))."""
import numpy as np, itertools, math
from scipy.optimize import linprog
rng=np.random.default_rng(7); K=24; ang=np.exp(2j*np.pi*np.arange(K)/K); inner=math.cos(math.pi/K)
def run(m,A,S,delta,F,starts=3,it=10):
    N=F.shape[0]; best=0
    PA=F[A].T                                             # N x |A|
    B=np.vstack([np.hstack([(a*PA).real,-(a*PA).imag]) for a in ang])    # Re(a p(x)) with coefficients c=u+iv
    SA=np.vstack([(a*F[S].conj()).real for a in ang])
    for s in range(starts):
        c=np.exp(2j*np.pi*rng.random(len(A))); p=PA@c; p/=abs(p).max(); old=0
        for _ in range(it):
            r=linprog(-p.real,SA,delta*inner*np.ones(len(SA)),np.ones((1,N)),[1],bounds=[(0,None)]*N,method="highs"); sig=r.x
            v=PA.T@sig
            r=linprog(-np.r_[v.real,-v.imag],B,inner*np.ones(len(B)),bounds=[(None,None)]*(2*len(A)),method="highs")
            c=r.x[:len(A)]+1j*r.x[len(A):]; p=PA@c; val=-r.fun
            assert abs(p).max()<=1+1e-7 and abs(F[S].conj()@sig).max()<=delta+1e-7
            if val<old*(1+1e-4): break
            old=val
        best=max(best,val)
    return best
delta=.1
for m in (2,3,4):
    X=np.array(list(itertools.product(range(3),repeat=m))); N=3**m; F=np.exp(2j*np.pi*((X@X.T)%3)/3); ix={tuple(x):i for i,x in enumerate(X)}
    neg=lambda A:sorted({ix[tuple((-X[a])%3)] for a in A})
    fam={"basis":[ix[tuple(np.eye(m,dtype=int)[i])] for i in range(m)],"coset e_1+U":[i for i in range(N) if X[i][0]==1]}
    for D in (2,4,8):
        if D*m<N-1: fam[f"random D={D}"]=sorted(rng.choice(np.arange(1,N),size=D*m,replace=False))
    fam["all W minus 0"]=list(range(1,N))
    for name,A in fam.items():
        q=run(m,A,neg(A),delta,F); print(f"m={m} {name:14s} |A|/m={len(A)/m:5.2f}: S=-A: Q/delta >= {q/delta:.2f}",end="")
        if len(A)<N-1: print(f";  S=W-0: Q/delta >= {run(m,A,list(range(1,N)),delta,F,starts=2)/delta:.2f}",end="")
        print(flush=True)
