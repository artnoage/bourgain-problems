# T3: Theorem 1 with the Addendum (K sheets) and the reduction of Section 7 (f(x)=e(jx)f_1(dx)), on a finite grid.
# q,h: the kink of 5.1 on F_0 and some extra bumps with qh=0 off F_0 (disjointness of spectra is NOT imposed; the
# identities f^(n)-g^(n)=2q^(k), f^(n)+g^(n)=(8i/K)h^(k) (n=Kk), f^(n)=g^(n) (K does not divide n), the moduli and the winding
# numbers do not need it).  With (1) of (RR) the identities give g^(n)=+-f^(n).
import numpy as np, sys
def step(u):
    u=np.clip(u,0,1); f=lambda x: np.where(x>0,np.exp(-1/np.maximum(x,1e-300)),0.0)
    return f(u)/(f(u)+f(1-u))
def make(G,iota=.06,seed=0):
    # y in [0,1) with y_0 = midpoint of I at y=0; original t = y + t0, I=(-iota,-iota/2)
    t0=-.75*iota; y=np.arange(G)/G; t=(y+t0+.5)%1-.5; x=t/iota
    c0,c1,c2,c3=-.25,0,.25,.5
    # b: [-pi/2,...,0 near c1, overshoot up to 3pi/4, pi/2 near c2]
    def bf(h):
        b1=-np.pi/2+np.pi/2*step((x-c0-.02)/.18); b2=(np.pi/2+h)*step((x-.02)/.12)-h*step((x-.15)/.08); return b1+b2
    lo,hi=0,np.pi/4
    for _ in range(100):
        m=(lo+hi)/2; F=np.sum(np.sin(2*bf(m))[(x>=c1)&(x<=c2)])
        lo,hi=(m,hi) if F>0 else (lo,m)
    b=bf(lo)
    q=np.where((x>=c0)&(x<=c2),np.cos(b),0.0); hh=np.where((x>=c1)&(x<=c2),.5*np.sin(b),0.0)+np.where((x>c2)&(x<=.75),.5*(1-step((x-.5)/.25)),0.0)
    q[np.abs(q)<1e-15]=0
    rng=np.random.default_rng(seed)
    for m in range(6):                       # extra bumps: disjoint intervals, alternately in q and h, sizes <= 1/2
        c=.15+.12*m; bump=step(1-np.abs(t%1-c)/.045)*rng.uniform(-.5,.5)
        if m%2: q=q+bump
        else: hh=hh+bump
    return y,x,b,q,hh
def sheets(K,G):
    y,x,b,q,h=make(G); c0,c1,c2,c3=-.25,0,.25,.5
    hp,hm=np.maximum(h,0),np.maximum(-h,0); fp,fm=np.arccos(1-2*np.clip(hp,0,1)),np.arccos(1-2*np.clip(hm,0,1)); r=np.sqrt(np.maximum(1-q*q,0))
    p=np.array([1j*r*np.exp(1j*fm),1j*r*np.exp(-1j*fm),-1j*r*np.exp(1j*fp),-1j*r*np.exp(-1j*fp)])
    A=(x>=c0)&(x<=c2); s=np.abs(np.sin(b)); p[:,A]=np.array([1j*s,1j*s,1j*np.sin(b),-1j*s])[:,A]
    B=(x>c2)&(x<=c3); psi=np.pi/2*(1-(x-c2)/(c3-c2)); p[:,B]=np.array([1j+0*x,1j+0*x,np.exp(1j*psi),-np.exp(1j*psi)])[:,B]
    eps=[1 if l%2==0 else -1 for l in range(K-4)]
    p=np.vstack([p]+[(e*1j*np.sqrt(np.maximum(1-q*q,0)))[None] for e in eps]) if K>4 else p
    # last quarter of the circle before y=1 inside I : interchange values so that p_l(1)=p_{l+1}(0)
    I2=(x>-1)&(x<-.75); I2&= (y>.5); u=(x-(-1))/.25      # u from 0 to 1 on [u+1,1]
    start=p[:,0].copy()                                   # values at y=0 (and on [0,v])
    vals=np.array([1j if v.imag>0 else -1j for v in start]); target=np.roll(vals,-1)
    # list of transpositions (i,-i) leading from vals to target
    cur=vals.copy(); sw=[]
    while not np.allclose(cur,target):
        up=[l for l in range(K) if cur[l].imag>0 and target[l].imag<0][0]; dn=[l for l in range(K) if cur[l].imag<0 and target[l].imag>0][0]
        sw.append((up,dn)); cur[up],cur[dn]=-1j,1j
    n=len(sw); idx=np.nonzero(I2)[0]
    cur=vals.copy()
    for m,(up,dn) in enumerate(sw):
        sel=idx[(u[idx]>=m/n)]; w=np.clip(u[sel]*n-m,0,1); 
        p[up,sel]=1j*np.exp(1j*np.pi*w); p[dn,sel]=-1j*np.exp(1j*np.pi*w)
    return q,h,p,target
def wind(f):
    d=np.angle(np.roll(f,-1)/f); assert np.max(np.abs(d))<2.5,np.max(np.abs(d)); return int(round(np.sum(d)/(2*np.pi)))
G=2**13
for K in (4,6,8,12,20):
    q,h,p,target=sheets(K,G)
    chk=max(np.max(np.abs(np.abs(p+q)-1)),np.max(np.abs(np.abs(p-q)-1))); mean=np.max(np.abs(p.sum(0)-4j*h))
    f1=(p+q).reshape(-1); g1=(p-q).reshape(-1)            # x=(y+l-1)/K
    Ff,Fg,Fq,Fh=np.fft.fft(f1)/(K*G),np.fft.fft(g1)/(K*G),np.fft.fft(q)/G,np.fft.fft(h)/G
    n=np.arange(K*G); no=n%K!=0
    e1=np.max(np.abs((Ff-Fg)[no])); k=np.arange(G)
    e2=np.max(np.abs((Ff-Fg)[K*k]-2*Fq)); e3=np.max(np.abs((Ff+Fg)[K*k]-8j/K*Fh))
    print('K=%2d: | |p_l+-q|-1 |<=%.1e, |sum p_l-4ih|<=%.1e, max jump of f_1 %.3f; wind f_1=%d, wind g_1=%d; f^=g^ off KZ: %.1e, f^-g^=2q^: %.1e, f^+g^=(8i/K)h^: %.1e'%(K,chk,mean,np.max(np.abs(np.roll(f1,-1)-f1)),wind(f1),wind(g1),e1,e2,e3))
# reduction to (a,b) and residue classes: take K'=4K0 sheets
for K0 in (1,2,3,5):
    KK=4*K0; q,h,p,_=sheets(KK,G); f1=(p+q).reshape(-1); g1=(p-q).reshape(-1); Nn=KK*G; w=wind(f1)
    assert w-wind(g1)==1
    for a,b in ((3,-2),(0,1),(-4,-1),(7,6)):
        d=a-b; j=a-d*w; M=Nn*abs(d); x=np.arange(M)     # grid x=i/M, then d*x lies on the grid i*sign(d)/Nn
        f=np.exp(2j*np.pi*((j*x)%M)/M)*f1[(np.sign(d)*x)%Nn]; g=np.exp(2j*np.pi*((j*x)%M)/M)*g1[(np.sign(d)*x)%Nn]
        Ff,Fg=np.fft.fft(f)/M,np.fft.fft(g)/M; n=np.arange(M); off=(n-j)%K0!=0
        exc=np.nonzero(np.abs(Ff-Fg)>1e-12)[0]
        print(' K=%d (a,b)=(%d,%d): wind f=%d, wind g=%d; |f^-g^| outside j+KZ: %.1e; all exceptional n in j+4KdZ: %s'%(K0,a,b,wind(f),wind(g),np.max(np.abs((Ff-Fg)[off])) if off.any() else 0,np.all((exc-j)%(4*K0*abs(d))==0)))
