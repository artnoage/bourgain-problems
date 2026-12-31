# Step 1 of Prop. 8 in the form of my second derivation: if int Tp d sigma <= c for all probability measures sigma with |sigma^|<=delta on S,
# then Tp <= c + g on G for some g = sum_{S} a_chi chi with sum |a_chi| <= c/delta.   Exact LPs on F_2^4 (real characters).
import numpy as np, itertools
from scipy.optimize import linprog
rng=np.random.default_rng(5); m=4
pts=list(itertools.product([0,1],repeat=m)); X=np.array([[(-1)**sum(a*b for a,b in zip(c,x)) for c in pts] for x in pts],float); N=16
worst=-9; cnt=0; bind=0
for _ in range(400):
    perm=rng.permutation(np.arange(1,N)); n=rng.integers(1,6); s=rng.integers(0,8)
    A1=perm[:n]; S=rng.permutation(np.arange(1,N))[:s]; delta=rng.choice([0.03,0.1,0.3])
    kh=rng.uniform(0.5,1,size=n)*rng.choice([-1,1],size=n)          # kappa^ on A_1
    p=rng.normal(size=n); p/=np.abs(X[:,A1]@p).max(); Tp=X[:,A1]@(kh*p)
    A=np.r_[X[:,S].T,-X[:,S].T] if s else None; b=np.full(2*s,delta) if s else None
    r=linprog(-Tp,A_ub=A,b_ub=b,A_eq=np.ones((1,N)),b_eq=[1],bounds=(0,None),method='highs'); c=-r.fun
    # variables a+ (s), a- (s), t : minimise t, Tp - X_S(a+ - a-) <= t, sum(a+ + a-) <= c/delta
    M=np.c_[-X[:,S],X[:,S],-np.ones(N)] if s else -np.ones((N,1))
    Aub=np.r_[M,np.r_[np.ones(2*s),0][None,:]]; bub=np.r_[-Tp,c/delta]
    r2=linprog(np.r_[np.zeros(2*s),1],A_ub=Aub,b_ub=bub,bounds=[(0,None)]*(2*s)+[(None,None)],method='highs')
    worst=max(worst,r2.fun-c); cnt+=1; bind+=abs(r2.fun-c)<1e-9
print(f"{cnt} random cases: max of (best t) - c = {worst:.2e} (must be <= 0 up to rounding); equality in {bind} cases")
# bent function: hypothesis of the finite form fails for E = all nonzero characters
for m in (2,4,6,8):
    k=m//2; P=np.array(list(itertools.product([0,1],repeat=m))); f=(-1.0)**((P[:,:k]*P[:,k:]).sum(1))
    Xc=(-1.0)**(P@P.T); h=Xc@f/2**m; p=f-h[0]; nu=(1+f)/2**m/(1+h[0])
    print(f"m={m}: bent f, max|nu^(chi)|, chi!=0: {np.abs(Xc@nu)[1:].max():.4f}, |int p dnu|/||p|| = {abs((p*nu).sum())/np.abs(p).max():.4f}")
