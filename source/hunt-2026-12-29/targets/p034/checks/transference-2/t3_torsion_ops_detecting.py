"""(B) Theorem 3 with torsion: Gamma_1 = Z x Z/4, Gamma_2 = Z.
(D) the operators U, W, V, T of Theorem 1 on finite groups: exact (rational) check of (1.4)-(1.6) on the Fourier side,
    numerical check of positivity and of the contraction property, P_delta -> P_delta.
(E) bounded moduli: product polynomials prod (1 + w z_i), F_i = {0,1}: ratio (cos(pi/(2p)))^m, unbounded (Schneider 1969, Thm 2.1).
(F) Remark 2: Y_t, |Y_t| = t 2^(t-1), triangular system for t <= 7 (exact integers); brute force over {-1,0,1}^Y for t <= 3.
"""
import numpy as np, itertools
from fractions import Fraction as Fr
rng=np.random.default_rng(3)

# ---------- (B)
F1=[(0,0),(1,1),(3,2),(2,3)]; F2=[0,1,3]
def fej(n,R): return max(Fr(0),1-Fr(abs(n),R+1))
def rnorm(R1,R2):
    a=1+sum(1/fej(n,R1)-1 for n,h in F1); b=1+sum(1/fej(n,R2)-1 for n in F2); return float(a*b)
X=[(f,g) for f in F1 for g in F2]
def grid(n): return np.exp(2j*np.pi*np.arange(n)/n)
def C(m1,m2):
    u,h,v=grid(m1),grid(4),grid(m2)
    return np.stack([np.einsum('i,j,k->ijk',u**f[0],h**f[1],v**g).ravel() for f,g in X],1)
big=C(64,64)
print("(B) torsion: Gamma_1 = Z x Z/4, F_1 =",F1,", Gamma_2 = Z, F_2 =",F2)
for R in [4,6,10,20]:
    M=2*R+1; S=C(M,M)
    a=rng.normal(size=(len(X),4000))+1j*rng.normal(size=(len(X),4000))
    r=np.abs(S@a).max(0)/np.abs(big@a).max(0)
    print("   R=%2d M=%2d: ratios in [%.4f, %.4f], 1/||rho|| >= %.4f"%(R,M,r.min(),r.max(),1/rnorm(R,R)))

# ---------- (D)  Gamma''=Z/60 -> Gamma=Z/12, D={-5..5}, kappa = Fejer (R=5) on the 60th roots of unity
n2,n1,R=60,12,5
kh={k%n2:fej(k,R) for k in range(-R,R+1)}
D=sorted(kh); phi=lambda k:k%n1
assert len({phi(k) for k in D})==len(D) and all(kh[(-k)%n2]==kh[k] for k in D)
bad=0
for _ in range(300):
    h=[Fr(int(x),7) for x in rng.integers(-9,10,n2)]          # coefficients of h on Gamma'' (rational)
    f=[Fr(int(x),5) for x in rng.integers(-9,10,n1)]          # coefficients of f on Gamma
    Wh=[Fr(0)]*n1
    for k in D: Wh[phi(k)]+=kh[k]*h[k]
    Uf=[Fr(0)]*n2
    for k in D: Uf[k]=kh[k]*f[phi(k)]
    lhs=sum(Wh[a]*f[(-a)%n1] for a in range(n1)); rhs=sum(h[k]*Uf[(-k)%n2] for k in range(n2))
    bad+=lhs!=rhs
print("(D) (1.4) exact, 300 random rational pairs, violations:",bad)
def tofun(c,n): return np.array(c,dtype=complex)@np.exp(2j*np.pi*np.outer(np.arange(n),np.arange(n))/n)
def four(f,n): return np.exp(-2j*np.pi*np.outer(np.arange(n),np.arange(n))/n)@f/n
k2=np.zeros(n2); 
for k in D:k2[k]=float(kh[k])
kap=tofun(k2,n2).real/n2; print("   kappa >= 0:",kap.min()>-1e-12," mass",kap.sum())
mp=0;cs=0;c1=0
for _ in range(500):
    f=rng.exponential(size=n1)*(rng.random(n1)<.3); fh=four(f,n1)
    u=np.zeros(n2,complex)
    for k in D:u[k]=k2[k]*fh[phi(k)]
    U=tofun(u,n2); mp=min(mp,U.real.min())
    g=rng.normal(size=n1)+1j*rng.normal(size=n1); gh=four(g,n1); u=np.zeros(n2,complex)
    for k in D:u[k]=k2[k]*gh[phi(k)]
    U=tofun(u,n2); cs=max(cs,abs(U).max()/abs(g).max()); c1=max(c1,abs(U).mean()/abs(g).mean())
    h=rng.exponential(size=n2)*(rng.random(n2)<.2); hh=four(h,n2); w=np.zeros(n1,complex)
    for k in D:w[phi(k)]+=k2[k]*hh[k]
    Wf=tofun(w,n1); mp=min(mp,Wf.real.min())
    g=rng.normal(size=n2)+1j*rng.normal(size=n2); hh=four(g,n2); w=np.zeros(n1,complex)
    for k in D:w[phi(k)]+=k2[k]*hh[k]
    Wf=tofun(w,n1); cs=max(cs,abs(Wf).max()/abs(g).max()); c1=max(c1,abs(Wf).mean()/abs(g).mean())
print("   U,W: min of images of nonnegative functions %.2e; max sup-norm factor %.4f; max L1 factor %.4f"%(mp,cs,c1))
# probability measures: V maps P_delta(G) to P_delta(G''), T maps P_delta(G'') to P_delta(G)
w=0
for _ in range(300):
    nu=rng.dirichlet(np.ones(n1)*.5); nh=np.exp(-2j*np.pi*np.outer(np.arange(n1),np.arange(n1))/n1)@nu
    v=np.zeros(n2,complex)
    for k in D:v[k]=k2[k]*nh[phi(k)]
    m=tofun(v,n2)/n2; w=min(w,m.real.min()); assert abs(m.sum()-1)<1e-9 and max(abs(v[1:]))<=max(abs(nh[1:]))+1e-12
    nu=rng.dirichlet(np.ones(n2)*.2); nh=np.exp(-2j*np.pi*np.outer(np.arange(n2),np.arange(n2))/n2)@nu
    v=np.zeros(n1,complex)
    for k in D:v[phi(k)]=k2[k]*nh[k]
    m=tofun(v,n1)/n1; w=min(w,m.real.min()); assert abs(m.sum()-1)<1e-9 and max(abs(v[1:]))<=max(abs(nh[1:]))+1e-12
print("   V,T: probability measures -> probability measures (min weight %.1e), coefficients off 0 do not increase"%w)

# ---------- (E)
print("(E) p(z)=prod_{i<=m}(1+w z_i), w=exp(i pi/p), all moduli = p: sup over (p-th roots)^m / 2^m = cos(pi/(2p))^m")
for p in [2,3,5,9]:
    w=np.exp(1j*np.pi/p); q=np.abs(1+w*grid(p)).max()/2
    print("   p=%d: one factor %.6f (cos(pi/2p)=%.6f), m=20: %.3e"%(p,q,np.cos(np.pi/2/p),q**20))

# ---------- (F)
def Y(t):
    sets=list(range(2**t)); vec={}
    for x in range(1,2**t):
        ev=[y for y in sets if y&~x==0 and bin(y).count('1')%2==0]
        assert len(ev)==2**(bin(x).count('1')-1)
        for s in range(1,bin(x).count('1')+1):
            E=set(rng.permutation(ev)[:2**(s-1)].tolist())
            vec[(x,s)]=np.array([1 if (y&x) in E else 0 for y in sets],dtype=np.int64)
    return vec
for t in range(1,8):
    V=Y(t); assert len(V)==t*2**(t-1)
    sg=np.array([(-1)**bin(y).count('1') for y in range(2**t)])
    ok=True
    keys=list(V); A=np.stack([V[k] for k in keys])
    for x in range(1,2**t):
        mask=np.array([1 if y&~x==0 else 0 for y in range(2**t)])
        val=A@(sg*mask)
        for (x1,s1),v in zip(keys,val):
            if x1==x: ok&= v==2**(s1-1)
            elif x&~x1!=0: ok&= v==0          # x not contained in x1
    print("(F) t=%d n=%3d |Y_t|=%4d = t2^(t-1): triangular identities %s, all vectors distinct and nonzero %s"%(t,2**t,len(V),ok,len({tuple(a) for a in A})==len(V) and A.sum(1).min()>0))
for t in [1,2,3]:
    V=Y(t); A=np.stack(list(V.values())); m=len(A); cnt=0
    L=np.array(list(itertools.product((-1,0,1),repeat=m//2)),dtype=np.int64); Rr=np.array(list(itertools.product((-1,0,1),repeat=m-m//2)),dtype=np.int64)
    s1=L@A[:m//2]; s2=Rr@A[m//2:]
    from collections import Counter
    c=Counter(map(tuple,s1)); cnt=sum(c.get(tuple(-r),0) for r in s2)
    print("    brute force t=%d: number of relations with coefficients in {-1,0,1}: %d (1 = only the trivial one)"%(t,cnt))
