# Ulam-type approximation of nu_E on a fine grid; checks (3.4), (A3)-type formula via Lemma 17 (i=1,2,3), omega vs kappa*log
import numpy as np, math
pi=math.pi
def Fv(v,E,t):
    k=np.floor(t/pi+0.5); t0=t-k*pi
    return k*pi+np.arctan2(np.maximum(np.cos(t0),0),(E-v)*np.cos(t0)-np.sin(t0))
def Finv(v,E,s): return pi/2-Fv(v,E,pi/2-s)
def cdf_forward(la,E,M=20000,it=4000,tol=1e-13):
    # G(t)=nu([0,t]) lifted, G(t+pi)=G(t)+1, G nondecreasing; stationarity: G(t)=1/2 sum [G(F^{-1}(t))-G(F^{-1}(0))]
    g=np.linspace(0,pi,M+1); G=g/pi
    def ev(G,x):
        k=np.floor(x/pi); return np.interp(x-k*pi,g,G)+k
    for n in range(it):
        N=0.5*sum(ev(G,Finv(v,E,g))-ev(G,Finv(v,E,np.array([0.0]))) for v in (la,-la))
        d=np.max(np.abs(N-G)); G=N
        if d<tol: break
    return g,G,ev,n,d
def h_of(la,E,**k):
    g,G,ev,n,d=cdf_forward(la,E,**k)
    # sigma = S_* nu ; h(x)=sigma([0,x]) = nu([pi/2-x,pi/2]) = Gext(pi/2)-Gext(pi/2-x)
    return (lambda x: ev(G,np.array([pi/2]))-ev(G,pi/2-np.asarray(x,float))),(g,G,ev,n,d)
def ids_mc(la,Es,n=2_000_000,seed=1):
    rng=np.random.default_rng(seed); cnt=np.zeros(len(Es)); Es=np.array(Es)
    R=400; steps=n//R
    r=np.full((R,len(Es)),np.inf)
    for s in range(steps+200):
        v=la*(2*rng.integers(0,2,size=(R,1))-1)
        r=Es-v-1/r
        r[r==0]=1e-300
        if s>=200: cnt+=np.sum(r<0,axis=0)
    return cnt/(R*steps)   # number of negative ratios u_{j+1}/u_j per site = density of eigenvalues > E
for la,E,b in [(0.7,1.1,1.15),(0.25,0.3,0.31),(1.0,1.8,1.85),(0.25,2.1,2.12)]:
    h,(g,G,ev,n,d)=h_of(la,E); hb,(gb,Gb,evb,nb,db)=h_of(la,b)
    x=np.linspace(-4,4,1601)
    D=0.5*sum(h(Fv(v,E,x)) for v in (la,-la))-h(x)
    Db=0.5*sum(hb(Fv(v,b,x)) for v in (la,-la))-hb(x)
    mc=ids_mc(la,[E,b])
    print(f"la={la} E={E}: iterations {n},{nb} residual {d:.1e}; D_E in [{D.min():.7f},{D.max():.7f}] vs 1-N(E) (Monte Carlo) {mc[0]:.5f}; D_b in [{Db.min():.7f},{Db.max():.7f}] MC {mc[1]:.5f}")
    # Lemma 17: i (N(b)-N(a)) = E[h_a(Phi_a(x))-h_a(Phi_b(x))], x~nu_b
    mids=0.5*(gb[1:]+gb[:-1]); w=np.diff(Gb)
    import itertools
    for i in (1,2,3):
        tot=0
        for word in itertools.product((la,-la),repeat=i):
            pa=mids.copy(); pb=mids.copy()
            for v in word: pa=Fv(v,E,pa); pb=Fv(v,b,pb)
            tot+=np.sum(w*(h(pa)-h(pb)))/2**i
        print(f"   Lemma 17, i={i}: {tot/i:.8f}  vs  N(b)-N(a) = D_E-D_b = {D.mean()-Db.mean():.8f}")
    # wrong variants, to see that the test can detect an error: x~nu_a instead of nu_b
    midsa=0.5*(g[1:]+g[:-1]); wa=np.diff(G)
    tot=0.5*sum(np.sum(wa*(h(Fv(v,E,midsa))-h(Fv(v,b,midsa)))) for v in (la,-la))
    print(f"   control (x~nu_a, not claimed): {tot:.8f}")
    om=np.max(np.abs(h(x)-hb(x))); t=b-E
    kap=max(np.max(ev(G,g+t)-ev(G,g)),np.max(evb(Gb,gb+t)-evb(Gb,gb)))
    print(f"   sup|h_a-h_b| = {om:.5f}, kappa(b-a) >= {kap:.5f}, kappa*log(1/(b-a)) = {kap*math.log(1/t):.5f}")
