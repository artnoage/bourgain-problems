# Tests of Proposition E: random sets in Z^2, Z^3 and the root systems A_n (n<=5).
# Delta(T), |mT_0| exact; minimal ellipsoid and volumes in floating point with checked margins.
import itertools, random, math, sys
import numpy as np
from scipy.spatial import ConvexHull, HalfspaceIntersection
random.seed(1); np.random.seed(1)
def det_int(M):
    M=[list(map(int,r)) for r in M]; n=len(M); s=1; prev=1
    for k in range(n-1):
        if M[k][k]==0:
            for i in range(k+1,n):
                if M[i][k]!=0: M[k],M[i]=M[i],M[k]; s=-s; break
            else: return 0
        for i in range(k+1,n):
            for j in range(k+1,n):
                M[i][j]=(M[i][j]*M[k][k]-M[i][k]*M[k][j])//prev
        prev=M[k][k]
    return s*M[-1][-1]
def minors(T,r): return [abs(det_int(c)) for c in itertools.combinations(T,r)]
def qi(Q):
    r=len(Q[0]) if Q else 0
    sums={(0,)*r:1}
    for b in Q:
        new={}
        for x,c in sums.items():
            for k in(-1,0,1):
                y=tuple(a+k*bb for a,bb in zip(x,b)); new[y]=new.get(y,0)+c
        sums=new
    return sums.get((0,)*r,1)==1
def qT(T):
    fam=[()]
    for t in T: fam+=[Q+(t,) for Q in fam if qi(Q+(t,))]
    return max(map(len,fam))
def layers(T,m):
    r=len(T[0]); T0={(0,)*r}|set(T)|{tuple(-a for a in t) for t in T}
    L=[{(0,)*r}]
    for j in range(m): L.append({tuple(a+b for a,b in zip(x,t)) for x in L[-1] for t in T0})
    return L
def min_ellipsoid(T,r,it=20000,tol=1e-10):
    # centred minimal ellipsoid {x: x^T M^{-1} x <= r}, M=sum p t t^T: D-optimal design; returns A with E=A(B)
    X=np.array(T,float); n=len(X); p=np.ones(n)/n
    for k in range(it):
        M=(X.T*p)@X; g=np.einsum('ij,jk,ik->i',X,np.linalg.inv(M),X)
        if g.max()<=r*(1+tol): break
        p=p*g/r; p/=p.sum()
    M=(X.T*p)@X; g=np.einsum('ij,jk,ik->i',X,np.linalg.inv(M),X)
    S=M*g.max()            # x^T S^{-1} x<=1 for all t: contains P; volume within (gmax/r)^{r/2} of the optimum
    A=np.linalg.cholesky(S); return A,g.max()/r,p
def omega(r): return math.pi**(r/2)/math.gamma(r/2+1)
def vol_polar(TT):
    TT=np.array(TT); hs=np.vstack([np.hstack([TT,-np.ones((len(TT),1))]),np.hstack([-TT,-np.ones((len(TT),1))])])
    H=HalfspaceIntersection(hs,np.zeros(TT.shape[1])); return ConvexHull(H.intersections).volume
stats=dict(n=0,r51=0,r52=9e9,ra=0,rc=9e9,santalo=0)
def check(T,r,ms,name=None,bohr=True):
    T=[t for t in dict.fromkeys(T) if any(t)]
    if len(T)<r: return False
    mn=minors(T,r); D=max(mn); g=math.gcd(*mn)
    if D==0 or g!=1: return False       # we want <T>=Z^r
    A,gap,p=min_ellipsoid(T,r); dA=abs(np.linalg.det(A))
    assert gap<1+1e-3
    r51=dA**2/(r**r/math.factorial(r)*D*D)
    if r==1: volP=2*max(abs(t[0]) for t in T)/dA; volPo=2/(max(abs(t[0]) for t in T)/dA)
    else:
        TT=np.array(T)@np.linalg.inv(A).T
        volP=ConvexHull(np.vstack([TT,-TT])).volume; volPo=vol_polar(TT)
    r52=volPo/(2**r/dA)
    assert r51<=gap**r*(1+1e-6),(T,r51); assert r52>=1-1e-6,(T,r52)
    assert volP*volPo<=omega(r)**2*(1+1e-6)
    assert volP<=(math.pi*math.e/r)**r*dA*(1+1e-6)
    L=layers(T,max(ms)); q=qT(T) if len(T)<=12 else None
    for m in ms:
        b1=(m+r)**r*volP*dA                       # first bound in (iii)
        b2=(math.pi*math.e*(1+m/r))**r*dA**2
        b3=(math.pi*math.e**2*(1+m/r))**r*D*D
        assert len(L[m])<=b1*(1+1e-9)<=b2*(1+1e-6) and b2<=b3*(1+1e-3),(T,m,len(L[m]),b1,b2,b3)
        stats['ra']=max(stats['ra'],(len(L[m])/b3)**(1/r))
    if q is not None:
        assert r<=q
        assert (D==1)==(q==r),(T,D,q)            # (b) and its converse
    if bohr:
        # (c): Haar measure on R^r/Z^r of {|chi_t(x)-1|<=eta}: Monte Carlo with x uniform
        X=np.random.rand(400000,r); Y=X@np.array(T,float).T
        d=2*np.abs(np.sin(np.pi*Y)).max(axis=1)
        for eta in (0.5,1.0,2.0,3.0):
            est=(d<=eta).mean(); bound=(eta/(math.e*math.pi))**r/D**2
            assert est+6*math.sqrt(max(est,1e-5)/400000)>=bound,(T,eta,est,bound)
            if est>1e-4: stats['rc']=min(stats['rc'],(est/bound)**(1/r))
    stats['n']+=1; stats['r51']=max(stats['r51'],r51); stats['r52']=min(stats['r52'],r52)
    if name: print(f"{name}: r={r} |T|={len(T)} Delta={D} q={q} (detA)^2={dA**2:.4f} r^r/r!={r**r/math.factorial(r):.4f} (5.1) ratio={r51:.4f} (5.2) ratio={r52:.4f} vol ratio Santalo={volP*volPo/omega(r)**2:.4f} |mT0|={[len(L[m]) for m in ms]}")
    return True
for r,B,N in ((1,9,60),(2,2,150),(2,9,150),(2,40,60),(3,1,150),(3,3,150),(3,9,60)):
    done=0
    while done<N:
        T=[tuple(random.randint(-B,B) for _ in range(r)) for _ in range(random.randint(r,r+5))]
        if len(set(T))<r: continue
        if check(T,r,(1,2,3,5)): done+=1
print("random sets:",stats)
for n in range(1,6):
    # A_n in the coordinates of the simple roots: e_i-e_j (i<j) = sum of consecutive unit vectors
    T=[tuple(1 if i<=k<j else 0 for k in range(n)) for i in range(n+1) for j in range(i+1,n+1)]
    check(T,n,(1,2,n,n+1) if n<5 else (1,2,3,5),name=f"A_{n}")
print("after A_n:",stats)
