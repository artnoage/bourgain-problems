# Example 4.4: pointwise bounds, branch, norm equivalence, harmonic measure (illustration, NOT a proof)
import numpy as np, mpmath as mp
rng=np.random.default_rng(7)
TP=2*np.pi
def rho(t,lam): return -np.expm1(-lam*t/TP)
def arg_branch(z_abs,theta,lam):
    """the unique t = theta mod 2pi with rho(t-2pi)<|z|<rho(t)"""
    T=-TP/lam*np.log1p(-z_abs); j=np.floor((T-theta)/TP)+1
    return theta+TP*j
# 1. pointwise bounds at random points, also extremely near to Gamma (both sides) and to T
worst=[np.inf,-np.inf]
for al,lam in ((.3,.5),(1.,1.),(2.5,.2),(.7,4.)):
    n=400000
    t=rng.uniform(0,60/lam,n); u=np.concatenate([rng.uniform(0,1,n//2),10.**(-rng.uniform(1,9,n//4)),1-10.**(-rng.uniform(1,9,n//4))])
    lo=np.maximum(0,rho(t-TP,lam)); hi=rho(t,lam); s=lo+u*(hi-lo); ok=(s>lo)&(s<hi)&(s>0)&(1-s>1e-9); s=s[ok]; t=t[ok]
    t2=arg_branch(s,np.mod(t,TP),lam)
    # check that the formula recovers t (points not within rounding of Gamma)
    bad=np.sum(abs(t2-t)>1e-6)
    q=np.exp(-al*lam*t/TP)/(1-s)**al
    print(f"alpha={al}, lambda={lam}: {len(s)} points, branch formula mismatches (rounding at Gamma) {bad}; |z^(i mu)|/(1-|z|)^alpha in [{q.min():.6f},{q.max():.6f}], allowed [{np.exp(-al*lam):.6f},1]")
# 2. continuity of the branch along random closed polygons in V, avoiding Gamma: continuous argument has increment 0, and equals the formula
def crosses(z0,z1,lam,m=400):
    x=z0+(z1-z0)*np.linspace(0,1,m); a=abs(x)
    if (a>=1).any() or (a<1e-3).any(): return True
    th=np.unwrap(np.angle(x)); t=arg_branch(a,np.mod(th,TP),lam); return np.max(abs(np.diff(t)-np.diff(th)))>1e-6
cnt=0;mx=0
lam=1.0
for _ in range(4000):
    z=[]
    r0=np.sqrt(rng.uniform(.01,.95)); z.append(r0*np.exp(1j*rng.uniform(0,TP)))
    for _ in range(12):
        w=z[-1]+(rng.normal()+1j*rng.normal())*.08
        if not crosses(z[-1],w,lam): z.append(w)
    if len(z)<4: continue
    x=np.concatenate([z[i]+(z[i+1]-z[i])*np.linspace(0,1,400) for i in range(len(z)-1)])
    cont=np.unwrap(np.angle(x)); form=arg_branch(abs(x),np.mod(np.angle(x),TP),lam)
    mx=max(mx,np.max(abs((form-form[0])-(cont-cont[0])))); cnt+=1
print(f"branch: {cnt} random polygonal paths in V, max |formula - continued argument| = {mx:.2e}")
# 3. norm equivalence
def norms(g,al,lam,tmax,nt=60000,nu=60):
    t=np.linspace(1e-3,tmax,nt)[:,None]; u=np.concatenate([[1e-9,1e-6,1e-3],np.linspace(.01,.99,nu),[1-1e-3,1-1e-6,1-1e-9]])[None,:]
    lo=np.maximum(0,rho(t-TP,lam)); hi=rho(t,lam); s=lo+u*(hi-lo); z=s*np.exp(1j*t); A=abs(g(z))
    return np.max((1-s)**al*A), np.max(np.exp(-al*lam*t/TP)*A)
def lac(al,q=2,n=16):
    def g(z):
        S=0
        for i in range(n): S=S+q**(i*al)*z**(q**i)
        return S
    return g
for al,lam in ((.3,.5),(1.,1.),(2.5,.2),(.7,3.)):
    tmax=TP/lam*np.log(1e5)
    tests={"1":lambda z:0*z+1,"(1-z)^-al":lambda z:(1-z)**(-al),"(1-e^{2i}z)^-al":lambda z:(1-np.exp(2j)*z)**(-al),"(1-.99z)^-2al":lambda z:(1-.99*z)**(-2*al),"lacunary":lac(al),"z^50":lambda z:z**50,"1/(1-z^7)^al":lambda z:(1-z**7)**(-al)}
    for _ in range(3):
        c=rng.normal(size=40)+1j*rng.normal(size=40); tests[f"random poly {_}"]=(lambda c:lambda z:np.polyval(c,z))(c)
    out=[]
    for name,g in tests.items():
        a,b=norms(g,al,lam,tmax,nt=20000,nu=24); out.append(f"{name}: {b/a:.4f}")
    print(f"alpha={al}, lambda={lam}: ratio ||(g z^(i mu))o psi|| / ||g||_alpha must be in [{np.exp(-al*lam):.4f},1]; "+"; ".join(out))
# 4. harmonic measure: walk on spheres from z0 in V; first exit through Gamma; how near to T does it get?
def dist_gamma(z,lam,K=3):
    # upper-accuracy distance to the spiral: sample t near the branches next to z and refine
    a=abs(z); T=-TP/lam*np.log1p(-a); th=np.mod(np.angle(z),TP); t0=th+TP*np.floor((T-th)/TP)
    best=np.full(z.shape,np.inf)
    for j in range(-K,K+2):
        c=t0+TP*j
        d=np.linspace(-np.pi,np.pi,241)[None,:]
        tt=np.maximum(c[:,None]+d,0); D=abs(rho(tt,lam)*np.exp(1j*tt)-z[:,None]); i=D.argmin(1); tb=tt[np.arange(len(z)),i]
        h=TP/240
        for _ in range(4):
            tt=np.maximum(tb[:,None]+h*np.linspace(-1,1,21)[None,:],0); D=abs(rho(tt,lam)*np.exp(1j*tt)-z[:,None]); i=D.argmin(1); tb=tt[np.arange(len(z)),i]; h/=10
        best=np.minimum(best,D.min(1))
    return best
lam=1.0; n=20000
z=np.full(n,rho(2.0,lam)*np.exp(2.0j)*.5+0j); alive=np.ones(n,bool); mxabs=abs(z).copy(); steps=0; hitT=0
while alive.any() and steps<3000:
    zi=z[alive]; d=np.minimum(dist_gamma(zi,lam),1-abs(zi)); stop=d<1e-5
    idx=np.where(alive)[0]
    hitT+=np.sum(stop&(1-abs(zi)<=1.5e-5)); alive[idx[stop]]=False
    mv=idx[~stop]; z[mv]=z[mv]+d[~stop]*np.exp(1j*rng.uniform(0,TP,len(mv))); mxabs[mv]=np.maximum(mxabs[mv],abs(z[mv])); steps+=1
print(f"walk on spheres: {n} paths, lambda=1, start |z|={rho(2.0,lam)*.5:.3f}; all absorbed: {not alive.any()}; stopped near T: {hitT}")
print("   P(max|z| > 1-d) for d=.3,.1,.03,.01,.003: ",[float(np.mean(mxabs>1-d)) for d in (.3,.1,.03,.01,.003)])
