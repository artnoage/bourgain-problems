# Lemma 20 (P1),(P2),(P3) incl. (8.1) Dirichlet form, (8.3) lower bound, (8.4) inertia, and the two-valued profile (8.8)
import numpy as np, itertools, sys
rng=np.random.default_rng(3)
def shape(L,K,ks):
    cs=[(1,1),(1,-1),(-1,1),(-1,-1)]
    return [(a,b) for a in range(-L,L+1) for b in range(-L,L+1) if all(t[0]*a+t[1]*b<=2*L-k for t,k in zip(cs,ks))]
nb=lambda x:[(x[0]+1,x[1]),(x[0]-1,x[1]),(x[0],x[1]+1),(x[0],x[1]-1)]
class Prof:
    def __init__(s,rho,E=0.0):
        s.r=np.array(rho); s.q=len(rho); s.E=E
        sg=[np.sign(s.r[j]*s.r[(j+1)%s.q]) for j in range(s.q)]
        s.sg=np.array(sg); s.phi=np.array([0.5*sum((-1)**i*sg[(j+i)%s.q] for i in range(s.q)) for j in range(s.q)])
        for j in range(s.q): assert abs(s.phi[j]+s.phi[(j+1)%s.q]-sg[j])<1e-12 and abs(s.phi[j])<=s.q/2
    def psi(s,x,nu,k):
        j=(x[0]+x[1]+1)%s.q; return np.exp(-nu*max(abs(x[0]),abs(x[1])))*s.r[j]*np.exp(k*s.phi[j])
    def v(s,x,nu,k): return s.E-sum(s.psi(y,nu,k) for y in nb(x))/s.psi(x,nu,k)
def H(p,sites,nu,k):
    idx={x:i for i,x in enumerate(sites)}; n=len(sites); M=np.zeros((n,n))
    for x,i in idx.items():
        M[i,i]=p.v(x,nu,k)-p.E
        for y in nb(x):
            if y in idx: M[i,idx[y]]=1
    return M
def test(p,L,K,nu,name):
    U=shape(L,K,(K,K+1,K,K)); S=set(U); bd={x for x in U if any(y not in S for y in nb(x))}
    Uo=[x for x in U if x not in bd]; sites=[x for x in Uo if x!=(0,0)]
    n=len(sites)
    # Dirichlet form
    k=rng.uniform(-1,1); M=H(p,sites,nu,k); h=rng.normal(size=n); g={x:h[i]/p.psi(x,nu,k) for i,x in enumerate(sites)}
    lhs=h@M@h; bonds={tuple(sorted((x,y))) for x in sites for y in nb(x)}
    rhs=-sum(p.psi(x,nu,k)*p.psi(y,nu,k)*(g.get(x,0)-g.get(y,0))**2 for x,y in bonds)
    EE=sum(abs(p.psi(x,nu,k)*p.psi(y,nu,k))*(g.get(x,0)-g.get(y,0))**2 for x,y in bonds)
    assert abs(lhs-rhs)<1e-8*(1+EE)
    rm=np.abs(p.r).min()*np.exp(-p.q/2); rp=np.abs(p.r).max()*np.exp(p.q/2); c5=(rm/rp)**2/10
    # best constant in (8.3): smallest eigenvalue of the form with |psi psi|
    idx={x:i for i,x in enumerate(sites)}; P=np.zeros((n,n))
    for x,y in bonds:
        w=abs(p.psi(x,nu,k)*p.psi(y,nu,k)); ax=1/p.psi(x,nu,k); ay=1/p.psi(y,nu,k)
        i=idx.get(x);j=idx.get(y)
        if i is not None: P[i,i]+=w*ax*ax
        if j is not None: P[j,j]+=w*ay*ay
        if i is not None and j is not None: P[i,j]-=w*ax*ay; P[j,i]-=w*ax*ay
    e0=np.linalg.eigvalsh(P)[0]; assert e0>=c5*L**-3
    # inertia with a much larger delta than allowed by the lemma: use the true constant e0min on a grid
    delta=c5*L**-3/(2*p.q); tau=4*delta*L**3/c5
    ks=np.linspace(-1,1-tau,15); ok=True
    for k0 in ks:
        a=np.linalg.eigvalsh(H(p,sites,nu,k0)); b=np.linalg.eigvalsh(H(p,sites,nu,k0+tau))
        ok&= (a<delta).sum()<=(b<-delta).sum()
    # monotone counting function N_0 along kappa
    kk=np.linspace(-1,1,81); N0=[(np.linalg.eigvalsh(H(p,sites,nu,t))<0).sum() for t in kk]
    mono=all(x<=y for x,y in zip(N0,N0[1:]))
    # measure of the bad set for some delta values
    kk=np.linspace(-1,1,401); mins=np.array([np.abs(np.linalg.eigvalsh(H(p,sites,nu,t))).min() for t in kk])
    bad=[(d,(mins<d).mean()*2) for d in (1e-1,3e-2,1e-2,3e-3)]
    print(f'{name} L={L} n={n} nu={nu}: lowest e.v. of E-form {e0:.3e} >= c5 L^-3={c5*L**-3:.1e}; (8.4) {ok}; N_0 non-decreasing {mono} ({N0[0]}->{N0[-1]}); bad measure {bad}')
for q in (3,5,7):
    r=rng.uniform(0.5,1.5,size=q)*rng.choice([-1,1],size=q)
    p=Prof(r,E=0.3)
    for L,K in ((6,3),(8,4)):
        for nu in (0.0,0.2,0.7): test(p,L,K,nu,f'random q={q}')
# two-valued profile
for q in (3,5,7,9,11):
    th=rng.uniform(0.2,3.0); r=[np.cos(th*(j-q/2)) for j in range(q)]; E=0.7; a=E-4*np.cos(th)
    p=Prof(r,E); vals=[p.v((j-1,0),0,0) for j in range(q)]
    R=a-4*np.sin(th)*np.tan(q*th/2)
    print('two-valued q',q,'max dev at j!=0',max(abs(vals[j]-a) for j in range(1,q)),' at j=0',abs(vals[0]-R))
