"""Point (g).  For A, S in F_2^m minus 0 let Q(A,S,delta)=max{ int p dsigma : p in C_A, |p|<=1, sigma probability, |sigma^|<=delta on S }.
(Characters are real, so real p suffice.)  Alternating linear programs from random starts give LOWER bounds of Q.
If Lemma 1 (T) held for a union of independent blocks with these A, Q would have to be <= c for a fixed delta.
Expected: Q = delta for a basis; Q/delta grows with D=|A|/m; so sets with unbounded |A|/dim fail the conclusion of Lemma 1."""
import numpy as np, itertools, math, sys
from scipy.optimize import linprog
rng=np.random.default_rng(5)
def Wm(m):
    X=np.array(list(itertools.product((0,1),repeat=m))); return X,(1-2*((X@X.T)%2)).astype(float)
def Q(F,A,S,delta,starts=4,it=12):
    N=F.shape[0]; best=0
    for s in range(starts):
        c=rng.choice([-1.,1.],size=len(A)); u=F[A].T@c; u/=np.abs(u).max(); old=0
        for _ in range(it):
            r=linprog(-u,np.r_[F[S],-F[S]],delta*np.ones(2*len(S)),np.ones((1,N)),[1],bounds=[(0,None)]*N,method="highs")
            sig=r.x; v=F[A]@sig
            r=linprog(-v,np.r_[F[A].T,-F[A].T],np.ones(2*N),bounds=[(None,None)]*len(A),method="highs")
            u=F[A].T@r.x; val=-r.fun
            if val<old*(1+1e-4): break
            old=val
        best=max(best,val)
    return best
delta=.1
def ix(m,v): return int("".join(map(str,v)),2)
def e(m,*I):
    v=[0]*m
    for i in I: v[i]^=1
    return ix(m,v)
for m in (4,6,7):
    X,F=Wm(m); N=2**m; fam={}
    fam["basis"]=[e(m,i) for i in range(m)]
    fam["e_i+e_j"]=[e(m,i,j) for i in range(m) for j in range(i)]
    h=m//2; fam["e_i+f_j"]=[e(m,i,h+j) for i in range(h) for j in range(m-h)]
    for D in (2,4,8,16):
        if D*m<N: fam[f"random D={D}"]=list(rng.choice(np.arange(1,N),size=D*m,replace=False))
    fam["all W minus 0"]=list(range(1,N))
    for name,A in fam.items():
        q=Q(F,A,A,delta); print(f"m={m} {name:15s} |A|/m={len(A)/m:6.2f}  S=A: Q>={q:.3f}  Q/delta>={q/delta:.2f}",end="")
        if len(A)<N-1:
            qa=Q(F,A,list(range(1,N)),delta,starts=2); print(f"   S=W-0: Q/delta>={qa/delta:.2f}",end="")
        print(flush=True)
# explicit measure for random sets: density prod(1+theta eps_g g) normalised, theta = 1/(2 sqrt D)
print("explicit measure for random A, all nontrivial coefficients small:")
for m,D in ((10,8),(12,16),(13,32),(14,64)):
    N=2**m; n=D*m; A=rng.choice(np.arange(1,N),size=n,replace=False); eps=rng.choice([-1.,1.],size=n); th=.5/math.sqrt(D)
    def fwht(a):
        a=a.copy(); h=1
        while h<len(a):
            a=a.reshape(-1,2,h); a=np.stack([a[:,0]+a[:,1],a[:,0]-a[:,1]],1).reshape(-1); h*=2
        return a
    c=np.zeros(N); c[A]=eps; p=fwht(c)
    bits=np.array([bin(x).count("1")&1 for x in range(N)],dtype=np.int8)
    ld=np.zeros(N); x=np.arange(N)
    for a,s in zip(A,eps): ld+=np.log1p(th*s*(1-2*bits[x&a]))
    w=np.exp(ld-ld.max()); w/=w.sum(); co=fwht(w); co[0]=0
    print(f" m={m} D={D}: max_(chi!=0)|sigma^(chi)|={abs(co).max():.3f} (theta={th:.3f}), int p dsigma/|p|_inf={(p@w)/abs(p).max():.3f}")
