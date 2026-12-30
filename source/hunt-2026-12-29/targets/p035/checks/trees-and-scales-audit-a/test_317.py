"""(3.17) and the KKT inequalities (my second derivation), with mpmath 40 digits, incl. very anisotropic x."""
import numpy as np, mpmath as mp
mp.mp.dps = 50
rng = np.random.default_rng(5)
EPS = mp.mpf(1)/72
def mpm(A): return mp.matrix(A.tolist())
def sqrt_and_inv(M):
    E,Q = mp.eigsy(M)
    n=M.rows
    D = mp.diag([mp.sqrt(max(E[i],mp.mpf(0))) for i in range(n)])
    Di = mp.diag([1/mp.sqrt(E[i]) for i in range(n)])
    return Q*D*Q.T, Q*Di*Q.T, E, Q
def dens(P):
    n=len(P)
    v = rng.normal(size=n)*rng.choice([0.3,1,5,50])
    a,b=-1e4,1e4
    for _ in range(100):
        t=(a+b)/2
        if (P*np.clip(v+t,-3,3)).sum()>1: b=t
        else: a=t
    c=np.clip(v+a,-3,3)
    c=[mp.mpf(float(z)) for z in c]
    # exact normalisation: correct by shrinking toward 1
    return c
worst317=mp.inf; worst_ratio=0; w_up=mp.inf; w_fo=mp.inf; w_conv=mp.inf
for trial in range(600):
    h=int(rng.integers(1,4)); n=int(rng.integers(h+1,10))
    P=rng.dirichlet(np.full(n,rng.choice([0.3,1,10]))); P=np.maximum(P,1e-4); P/=P.sum()
    Pm=[mp.mpf(float(p)) for p in P]; s=sum(Pm); Pm=[p/s for p in Pm]
    scales=10.0**(-rng.uniform(0,6,size=h))
    Q,_=np.linalg.qr(rng.normal(size=(h,h)))
    x=mpm((rng.standard_t(2,size=(n,h))*scales)@Q)
    def Ev(c): return mp.matrix([[sum(Pm[i]*c[i]*x[i,j] for i in range(n))] for j in range(h)])
    def normalize(c):
        m=sum(Pm[i]*c[i] for i in range(n)); # shift is tiny
        return [ci+(1-m) for ci in c]
    a=normalize(dens(P)); b=normalize(dens(P)); b2=normalize(dens(P))
    mean=Ev([1]*n)
    C=mp.matrix(h,h)
    for i in range(n):
        for j in range(h):
            for k in range(h):
                C[j,k]+=Pm[i]*(x[i,j]-mean[j])*(x[i,k]-mean[k])
    S,Si,E,U=sqrt_and_inv(C)
    p=Ev(b); p1=Ev(b2); xa=Ev(a)
    def Th(pp,aa):
        w=pp-Ev(aa); D,Di,_,_=sqrt_and_inv(C-EPS*w*w.T); return -sum(D[i,i] for i in range(h)),w,D,Di
    t0,w,D,Di=Th(p,a); t1,_,_,_=Th(p1,a)
    d=mp.norm(p1-p)
    if d==0: continue
    worst317=min(worst317,(d-(t1-t0))/d)
    worst_ratio=max(worst_ratio,abs(t1-t0)/d)
    # derivative inequality: Theta is convex in p, gradient G=eps D^{-1} w ; |<G,v>|<=|v| and <D^-1 w,w> >= <S^-1 w,w>
    G=EPS*(Di*w)
    v=p1-p
    w_fo=min(w_fo,((t1-t0)-(G.T*v)[0])/ (abs(t0)))   # convexity
    w_up=min(w_up,((Di*w).T*w)[0]-((Si*w).T*w)[0])
    # joint convexity in (a,p)
    lam=mp.mpf('0.37')
    am=[lam*a[i]+(1-lam)*b2[i] for i in range(n)]; pm=lam*p+(1-lam)*p1
    tm=Th(pm,am)[0]; tb=Th(p1,b2)[0]
    w_conv=min(w_conv,(lam*t0+(1-lam)*tb-tm)/abs(tm))
print('min (|p1-p|-(dTheta))/|p1-p| =',mp.nstr(worst317,8),' max |dTheta|/|dp| =',mp.nstr(worst_ratio,8),'(bound 1/sqrt(72)*sqrt2*... <=1)')
print('min convexity defect',mp.nstr(w_fo,5),' min <D^-1w,w>-<S^-1w,w>',mp.nstr(w_up,5),' min joint convexity defect',mp.nstr(w_conv,5))
