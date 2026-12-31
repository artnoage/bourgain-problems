"""End-to-end check of Step D of the second derivation: N^t > 0, int N^t = 1, mean over t of int p^t N^t,
and the bound of the coefficients of N^t by the maximum in (4.2)."""
import numpy as np, itertools
rng=np.random.default_rng(1)
k0=1/(2*np.sqrt(np.e))
def run(q,D,overl,extra=0):
    # Gamma = Z_q^nV x Z_q^2, V = Z_q^nV ; X = {x1,x2} last two unit vectors plus a V-part
    nV=2*D-overl+extra; dim=nV+2
    shape=(q,)*dim
    grid=np.indices(shape).reshape(dim,-1)          # points of the dual group
    w=np.exp(2j*np.pi/q)
    ch=lambda g: w**((np.array(g)@grid)%q)
    E=np.eye(dim,dtype=int)
    v=[rng.integers(0,q,dim)*np.r_[np.ones(nV,int),0,0] for _ in range(2)]
    H0=[list(range(D)),list(range(D-overl,2*D-overl))]
    x=[(E[nV+i]+rng.integers(0,q,dim)*np.r_[np.ones(nV,int),0,0])%q for i in range(2)]
    eps=[rng.choice([-1,1],D) for _ in range(2)]
    phi0=[];S=[]
    for i in range(2):
        pr=np.ones(grid.shape[1],complex)
        for e,h in zip(eps[i],H0[i]): pr*=1+1j*D**-.5*e*ch(E[h]).real
        phi0.append(k0*pr.imag)
        S.append(sum(e*ch(E[h]+v[i]) for e,h in zip(eps[i],H0[i])))
    assert max(np.abs(f).max() for f in phi0)<=.5+1e-12
    T=np.exp(2j*np.pi*np.arange(8)/8); acc=0; mx=0; mn=9
    for t in itertools.product(T,T):
        N=np.ones(grid.shape[1]); p=0
        for i in range(2):
            N=N*(1+(t[i]*ch(x[i]+v[i])*phi0[i]).real); p=p+t[i]*ch(x[i])*S[i]
        assert abs(N.mean()-1)<1e-12; mn=min(mn,N.min()); acc+=(p*N).mean()
        c=np.abs(np.fft.fftn(N.reshape(shape)))/N.size; c.flat[0]=0; mx=max(mx,c.max())
    acc/=64
    f=lambda u: (np.abs(np.fft.fftn(u.reshape(shape)))/u.size).max()
    M=max(f(phi0[0]),f(phi0[1]),f(phi0[0]*phi0[1]))
    pred=(0.5 if q==2 else 0.25)*k0*np.sqrt(D)*2
    print(f"q={q} D={D} ov={overl}: min N={mn:.3f}, mean int pN={acc.real:.6f} (formula {pred:.6f}), max|N^(chi)|={mx:.4f} <= max in (4.2)={M:.4f}")
    assert abs(acc-pred)<1e-10 and mn>0 and mx<=M+1e-12
for a in [(2,4,0),(2,6,1),(2,7,0),(2,8,2),(3,4,1),(3,5,1),(4,4,1),(5,3,0),(6,3,1)]: run(*a)
