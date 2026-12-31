# Lemma 4 on the circle (grid of N points, all frequencies used are far below N/2) and on the 2-torus.
import numpy as np, itertools, math
rng=np.random.default_rng(5)
def isotropic(sv,nu,it=3000,tol=1e-11):
    # sv: points x characters matrix (values s(x)); fixed point of R^{-1}= n int v v*/<Rv,v> dnu
    n=sv.shape[1]; R=np.eye(n,dtype=complex)
    for k in range(it):
        q=np.real(np.einsum('xi,ij,xj->x',sv.conj(),R,sv))          # <R v,v>, v=s(x)
        C=n*(sv.T*(nu/q))@sv.conj()                                   # sum nu v v^*/<Rv,v>
        Rn=np.linalg.inv(C); Rn*=n/np.trace(Rn).real
        if np.abs(Rn-R).max()<tol*np.abs(Rn).max(): R=Rn; break
        R=Rn
    return R,k
def test(points_chars,S,T,nu,na=12):
    ch=points_chars
    S=list(S); Sset=set(S)
    Sp=[s for s in S if all(tuple(a+b for a,b in zip(s,t)) in Sset for t in T)]
    if not Sp: return None
    c=1-len(Sp)/len(S); n=len(S)
    sv=np.array([ch(s) for s in S]).T
    R,k=isotropic(sv,nu)
    q=np.real(np.einsum('xi,ij,xj->x',sv.conj(),R,sv)); w=np.sqrt(n/q)
    B=(sv.T*(nu*w*w))@sv.conj()
    phi=sv*w[:,None]
    K=phi@np.linalg.solve(B.T,phi.conj().T)                       # K(x,x')
    e1=np.abs(np.real(np.diag(K))-n).max()
    if not np.isfinite(K).all() or np.linalg.cond(B)>1e11: return 'unstable'
    kk=np.abs(K)**2/n
    e2=np.abs(kk@nu-1).max(); e3=(kk.max()-n)
    # projection onto span(T) in L^2(nu)
    tv=np.array([ch(t) for t in T]).T; Gt=(tv.T*nu)@tv.conj()
    worst=-9;
    tests=[ch(tuple(rng.integers(-9,10,size=len(S[0])))) for _ in range(na)]
    tests+=[np.sign(rng.normal(size=len(nu)))+0j for _ in range(4)]
    tests+=[ch(t) for t in T[:4]]
    # bang-bang functions made from the span of T: phase of a random element of span(T)
    for _ in range(8):
        p=tv@(rng.normal(size=len(T))+1j*rng.normal(size=len(T))); tests.append(p/np.maximum(np.abs(p),1e-300))
    gap=9
    for a in tests:
        b=(tv.conj()*(nu*a)[:,None]).sum(0); coef=np.linalg.lstsq(Gt.T,b,rcond=None)[0]; h=tv@coef
        nh=(nu*np.abs(h)**2).sum()
        I=np.real((nu*a.conj())@kk@(nu*a))
        gap=min(gap,2*c+2*I-nh); worst=max(worst,nh/(2*c+2*I) if c+I>0 else 0)
        assert nh<=2*c+2*I+1e-7,(nh,c,I)
        # the sharper intermediate form |h|<= c^{1/2}+I^{1/2}
        assert math.sqrt(nh)<=math.sqrt(c)+math.sqrt(max(I,0))+1e-7
    return n,c,e1,e2,e3,k,worst
N=480; x=np.arange(N)/N
ch1=lambda s: np.exp(2j*np.pi*((s[0]*np.arange(N))%N)/N)
res=[]; unstable=0
for trial in range(80):
    kind=trial%4
    if kind==0: dens=np.exp(6*np.cos(2*np.pi*x)+3*np.cos(2*np.pi*3*x+1))
    elif kind==1: dens=np.abs(sum(rng.normal()*ch1((j,)) for j in range(12)))**2+1e-9
    elif kind==2: dens=np.where((x<.12)|((x>.5)&(x<.56)),1.0,1e-6)
    else: dens=rng.exponential(size=N)
    nu=dens/dens.sum()
    base=sorted(set(int(v) for v in rng.integers(1,8,size=rng.integers(1,4))))
    T=[(0,)]+[(b,) for b in base]+[(-b,) for b in base]
    S={(0,)}
    J=int(rng.integers(3,9))
    for _ in range(J): S={(a[0]+t[0],) for a in S for t in T}
    cap={0:14,1:30,2:9,3:60}[kind]
    if len(S)>cap: S=set(sorted(S,key=lambda v:(abs(v[0]),v))[:cap])
    r=test(ch1,S,T,nu)
    if r=='unstable': unstable+=1
    elif r: res.append(r)
print("circle: tests",len(res)," numerically unstable, not counted:",unstable," max |K(x,x)-|S||",max(r[2] for r in res)," max marginal error",max(r[3] for r in res)," max(k)-|S|",max(r[4] for r in res)," max ratio lhs/rhs",round(max(r[6] for r in res),4)," c range",round(min(r[1] for r in res),3),round(max(r[1] for r in res),3)," |S| up to",max(r[0] for r in res)," iterations up to",max(r[5] for r in res))
# (2-torus: see t5b_torus.py)
