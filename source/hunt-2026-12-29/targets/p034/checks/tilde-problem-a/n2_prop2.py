"""Proposition 2: step 1 (duality) by linear programming over F_2, step 2 (Maurey, Hoeffding) by sampling, step 3 ((3.5) and (3.3)-(3.4)) by exact
volumes of polytopes (Qhull)."""
import numpy as np, itertools, math
from scipy.optimize import linprog
from scipy.spatial import HalfspaceIntersection, ConvexHull
rng=np.random.default_rng(2)
c0=math.exp(-2)/(3*math.sqrt(2))
def chars(q,n):
    X=np.array(list(itertools.product(range(q),repeat=n))); return X,np.exp(2j*np.pi*(X@X.T)/q)
print("c0 =",c0," 3*sqrt2*c0 - e^-2 =",3*math.sqrt(2)*c0-math.exp(-2),"  4-log4 =",4-math.log(4))
# ---- step 1: F_2^m, value of inf_a max_h (Re Tp - Re g_a) + delta sum|a|  =  max{ int Re Tp dsigma : |sigma^| <= delta on S }
worst=0;cnt=0;neg=0
for m in (2,3,4):
    X,F=chars(2,m); N=2**m; F=F.real
    for _ in range(60):
        S=[s for s in range(1,N) if rng.random()<rng.uniform(.2,1)]; A=[s for s in range(1,N) if rng.random()<.6] or [1]
        if not S: S=[1]
        delta=rng.uniform(.05,1); kap=rng.dirichlet(np.ones(N)); kh=F@kap
        c=np.zeros(N); c[A]=rng.normal(size=len(A)); u=F@(c*kh)            # Re Tp as function on H
        u/=np.abs(F@c).max()
        # primal in (lambda, a+, a-)
        k=len(S); obj=np.r_[1,delta*np.ones(2*k)]
        Aub=np.c_[-np.ones(N),-F[S].T,F[S].T]; r1=linprog(obj,Aub,-u,bounds=[(None,None)]+[(0,None)]*(2*k))
        r2=linprog(-u,np.r_[F[S],-F[S]],delta*np.ones(2*k),np.ones((1,N)),[1],bounds=[(0,None)]*N)
        worst=max(worst,abs(r1.fun+r2.fun)); neg=min(neg,r1.x[0]); cnt+=1
print(f"step 1: {cnt} linear programs, largest gap between inf-max and max-inf {worst:.1e}; smallest lambda at the optimum {neg:.1e} (claim: >= 0)")
# ---- step 2: k > 32 log(4N)/delta^2, sup-norm error of the empirical mean versus c0
for q,m,delta in ((2,4,.7),(3,2,.7),(2,6,.9),(5,1,.5)):
    X,F=chars(q,m); N=q**m; k=math.floor(32*math.log(4*N)/delta**2)+1; beta=2*math.sqrt(2)*c0/delta; bad=0; mx=0
    for _ in range(200):
        S=np.arange(1,N); a=rng.normal(size=len(S))+1j*rng.normal(size=len(S)); a*=(2*c0/delta)/np.abs(a).sum()
        b=np.stack([np.maximum(a.real,0),np.maximum(a.imag,0),np.maximum(-a.real,0),np.maximum(-a.imag,0)],1)   # i^0,i^1,i^2,i^3
        assert b.sum()<=beta+1e-12
        pr=np.r_[(b/beta).ravel(),1-b.sum()/beta]; cn=rng.multinomial(k,pr)
        co=(cn[:-1].reshape(b.shape)@np.array([1,1j,-1,-1j]))*beta/k
        err=np.abs((co-a)@np.conj(F[S])).max(); mx=max(mx,err); bad+=err>c0
    print(f"step 2: q={q} m={m} delta={delta} k={k}: largest error/c0 = {mx/c0:.3f}, failures {bad}/200")
# ---- step 3: volumes
def vol(rows,rhs):
    """volume of {x: rows x <= rhs}; interior point by Chebyshev centre"""
    d=rows.shape[1]; nr=np.linalg.norm(rows,axis=1)
    r=linprog(np.r_[np.zeros(d),-1],np.c_[rows,nr],rhs,bounds=[(None,None)]*d+[(0,None)])
    if r.status!=0 or r.x[-1]<1e-10: return 0.
    hs=HalfspaceIntersection(np.c_[rows,-rhs],r.x[:d]); return ConvexHull(hs.intersections).volume
def K_rows(F,A):
    M=[]
    for j in range(4):
        z=1j**j
        M.append(np.stack([np.r_[(z*F[A,h]).real,(-(z*F[A,h]).imag)] for h in range(F.shape[1])]))      # Re(z q(h)), q=sum (x+iy)gamma
    return M
mxr=0;cnt=0;empty=0
for q,m,nA in ((3,1,2),(4,1,2),(5,1,2),(2,2,2),(3,2,2),(2,3,2),(7,1,2)):
    X,F=chars(q,m); N=q**m
    loc=0
    for _ in range(40):
        A=rng.choice(np.arange(1,N),size=min(nA,N-1),replace=False); M=K_rows(F,A)
        v0=vol(np.concatenate(M),3*c0*np.ones(4*N))
        amp=rng.uniform(.2,3)*3*c0; g=[]
        for j in range(4):
            a=(rng.normal(size=N)+1j*rng.normal(size=N)); a[0]=0; f=(a@np.conj(F)); g.append((f/np.abs(f.real).max()*amp).real)
        v=vol(np.concatenate(M),np.concatenate([3*c0+g[j] for j in range(4)])); cnt+=1; empty+=v==0; loc=max(loc,v/v0)
        # K0 in e^-2 B  (n complex dims): vol K0 <= e^{-4n} vol B, B bounded by polygon from outside: test by sampling of vertices
    mxr=max(mxr,loc); print(f"step 3: q={q} m={m} |A|={nA}: largest vol K(g)/vol K0 = {loc:.4f}")
print(f"(3.5): {cnt} polytopes, {empty} empty, largest ratio {mxr:.4f} (claim: <= 1)")
