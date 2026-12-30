# Monte Carlo test of (4.21)-(4.22): conditional expectation of the postponed sum over a box B_n, dependent frequencies,
# tiny tau_j allowed. Scaled-down numbers: m_n=10,m_{n+1}=13, chi=2^{-0.7*13}, |l|<=4 so that the hypothesis of Lemma 4.4(a) holds.
import numpy as np, itertools, math
rng=np.random.default_rng(7)
mn,mn1=10,13; chi=2.0**(-0.7*13); Kc=4
assert 1.5*Kc*2.0**-mn1<=chi/2
worst=0; worst1=0
for tr in range(40):
    N=int(rng.integers(2,6))
    tau=2.0**(-rng.uniform(mn-2,mn+9,size=N))
    def half(m):
        i=np.maximum(0,np.ceil(np.log2(tau)+m)); return tau*2.0**(-i)
    bn,bn1=half(mn),half(mn1)
    gn=np.maximum(1,2.0**-mn/tau); gn1=np.maximum(1,2.0**-mn1/tau)
    # box B_n centred at 0
    A=rng.dirichlet(np.ones(N),size=N)*0.5*rng.choice([-1,1],size=(N,N))
    fr=rng.uniform(1,5)*2.0**mn
    om=lambda v,e: e+v+(np.sin(v*fr)/fr)@A.T
    L=[l for l in itertools.product(range(-2,3),repeat=N) if 0<sum(map(abs,l))<=Kc]
    L=np.array(L); L=L[rng.permutation(len(L))[:150]]
    # e chosen so that many l are resonant: e in the span orthogonal to a few l
    e=rng.integers(-2,3,size=N).astype(float)+rng.uniform(-1,1,size=N)*2.0**-mn*rng.choice([0,1])
    x=10.0**(-rng.uniform(0,3,size=len(L)))
    n=100000
    v=bn*rng.uniform(-1,1,size=(n,N))
    c=(np.floor((v+bn)/(2*bn1))+.5)*2*bn1-bn        # centre of B_{n+1}(v)
    assert np.all(np.abs(v-c)<=bn1*(1+1e-9))
    res=np.abs(om(c,e)@L.T)<chi
    g_n=np.array([gn[l!=0].max() for l in L]); g_n1=np.array([gn1[l!=0].max() for l in L])
    pr=res.mean(axis=0); bound=8*2.0**mn*chi*g_n
    worst1=max(worst1,((pr-4*np.sqrt(pr/n+1e-12))/bound).max())
    lhs=(res*(g_n1*x)).sum(axis=1).mean(); rhs=8*2.0**mn*chi*(g_n*x).sum()
    worst=max(worst,lhs/rhs)
print("(4.21) max ratio",worst1,"  (4.22) max ratio",worst)
