"""Sanity check (not part of the proof) of the structure used in Section 6:
if H_[1,n] has two eigenvalues in I=[E0-d,E0+d] then for every j the arc J_j^L(R d) or J_j^R(R d) misses only a short arc.
We take close pairs of eigenvalues of random potentials, choose E0 in I, and compute, for every j, the lengths of the
uncovered arcs (exact lifts by Sturm counting in multiprecision)."""
import numpy as np, mpmath as mp
mp.mp.dps=50
rng=np.random.default_rng(3)
def H(lam,V):
    n=len(V); return np.diag(lam*np.asarray(V,float))+np.diag(np.ones(n-1),1)+np.diag(np.ones(n-1),-1)
def lift_all(E,lam,V):
    """lifted theta^L_j, j=0..n (decreasing in E)"""
    u0,u1=mp.mpf(0),mp.mpf(1); out=[mp.mpf(0)]; c=0; lamm=mp.mpf(lam)
    for j,v in enumerate(V,1):
        u2=(E-lamm*int(v))*u1-u0
        th=mp.atan2(u1,u2)%mp.pi
        out.append(th-mp.pi*c)
        if u2*u1>0: c+=1
        u0,u1=u1,u2
    return out
eps=0.15; R=24/eps
worst=0; pairs=0; mult=0
for trial in range(4000):
    lam=float(rng.choice([0.3,0.45])); n=int(rng.integers(60,160)); V=rng.choice([-1,1],n)
    ev=np.linalg.eigvalsh(H(lam,V)); g=np.diff(ev); k=int(np.argmin(g))
    if not (1e-9<g[k]<1e-3): continue
    d=mp.mpf(g[k]); E0=mp.mpf(ev[k])+d*mp.mpf(rng.random())
    a=[lift_all(E0-R*d,lam,V),lift_all(E0+R*d,lam,V)]
    b=[lift_all(E0-R*d,lam,V[::-1]),lift_all(E0+R*d,lam,V[::-1])]
    a1=[lift_all(E0-d,lam,V),lift_all(E0+d,lam,V)]
    b1=[lift_all(E0-d,lam,V[::-1]),lift_all(E0+d,lam,V[::-1])]
    for j in range(n+1):
        gl=max(mp.mpf(0),mp.pi-(a[0][j]-a[1][j])); gr=max(mp.mpf(0),mp.pi-(b[0][n-j]-b[1][n-j]))
        worst=max(worst,float(min(gl,gr)))
        ol=a1[0][j]-a1[1][j]; orr=b1[0][n-j]-b1[1][n-j]
        assert max(ol,orr)>=mp.pi/2-mp.mpf(10)**(-8), (trial,j)
    pairs+=1
    if pairs>=120: break
print("pairs tested",pairs,"R=",R,"largest min(uncovered L, uncovered R) =",worst,"; bound 2*eps=",2*eps)
