# Proposition 1, d=2, p=1: exponents e_j = log Q(nu_j)/log rho for structured initial measures (illustration only)
import numpy as np
rng=np.random.default_rng(5)
n=8; rho=2.0**-n; R=8; N=int(2*R/rho)      # domain [-R,R)^2
def hist(pts,w):
    k=np.floor((pts+R)/rho).astype(int); ok=((k>=0)&(k<N)).all(1); 
    H=np.zeros((N,N)); np.add.at(H,(k[ok,0],k[ok,1]),w[ok]); return H/H.sum()
def sample(H,m):
    c=np.cumsum(H.ravel()); i=np.searchsorted(c,rng.random(m)*c[-1]); return np.stack([i//N,i%N],1)*rho-R+rho*rng.random((m,2))
def Q(H): return (H**2).sum()
def cantor(m,lev,ratio):     # points of a Cantor set with 2 maps of the given ratio
    x=np.zeros(m)
    for i in range(lev): x+=rng.integers(0,2,m)*(1-ratio)*ratio**i
    return x
m=3_000_000
def step(H,law):
    x=sample(H,m); g=law(m); y=np.stack([g[:,0]*x[:,0]-g[:,1]*x[:,1],g[:,1]*x[:,0]+g[:,0]*x[:,1]],1)
    G=hist(y,np.ones(m)); F=np.fft.rfft2(G); A=np.fft.irfft2(np.abs(F)**2,s=(N,N)); A=np.fft.fftshift(np.maximum(A,0)); return A/A.sum(), Q(G)
def scal(kap):
    def f(m):
        t=.5+.5*(cantor(m,40,2**(-1/kap)) if kap<1 else rng.random(m)); return np.stack([t,0*t],1)
    return f
def rot4(m):
    t=.5+.5*rng.random(m); q=rng.integers(0,4,m); return np.stack([t*np.array([1,0,-1,0])[q],t*np.array([0,1,0,-1])[q]],1)
def heavy(H,eps):     # max mass of a tube of width rho^{1-eps} (coarse search over directions)
    k=np.argwhere(H>0); w=H[H>0]; x=k*rho-R; b=0
    for a in np.linspace(0,np.pi,181)[:-1]:
        s=x@np.array([np.cos(a),np.sin(a)]); h=np.bincount(((s+20)/(rho**(1-eps))).astype(int),weights=w); b=max(b,(h[:-1]+h[1:]).max())
    return b
th=2*np.pi*rng.random(m)
init={
 'line through 0':np.stack([rng.uniform(-1,1,m)*.8,rng.uniform(-1,1,m)*.6],1)*0+np.outer(rng.uniform(-1,1,m),[.8,.6]),
 'circle arc':np.stack([np.cos(th/6),np.sin(th/6)],1),
 'C_{1/2}xC_{1/2} (dim 1)':np.stack([cantor(m,14,.25),cantor(m,14,.25)],1),
 '16 lines, spacing 1/16 (dim 1 at fine scales)':np.stack([rng.uniform(-1,1,m),rng.integers(0,16,m)/16],1),
 '6 lines within rho^{1/2}':np.stack([rng.uniform(-1,1,m),rng.integers(0,6,m)/6*rho**.5],1),
}
for name,x in init.items():
    H=hist(x,np.ones(m)); 
    print("%-46s heavy tube mass (eps=.25,.5): %.2f %.2f"%(name,heavy(H,.25),heavy(H,.5)))
    for ln,law in (('scalars, kappa=1',scal(1.)),('scalars, kappa=.3',scal(.3)),('C4 x scalars',rot4)):
        A=H; e=[np.log(Q(A))/np.log(rho)]
        for j in range(2):
            A,_=step(A,law); e.append(np.log(Q(A))/np.log(rho))
        print("      %-20s exponents of Q(nu_j), j=0,1,2: "%ln,np.round(e,2))
