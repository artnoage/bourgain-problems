# Test of 25.5: count (25.17) for adversarial f, E; near-kernel dimension of T(0); size of T(s)^{-1} on real s; and what happens inside the excluded window.
import numpy as np, scipy.sparse as sp
rng=np.random.default_rng(1)
om=(np.sqrt(5)-1)/2; c0=.38; tau=1.01
dT=lambda x:np.abs(x-np.round(x))
def count(k,R,p,eta,f0e,wj):
    # potential at t_*: a_j sin(pi (n1+n2-p) om)+w_j ; a_j=2cos(pi(phi-j om)) up to a common sign, phi=1/2+eta
    I=np.arange(int(np.ceil(p/2-k)),int(np.floor(p/2+k))+1); n1,n2=np.meshgrid(I,I,indexing='ij'); j=n1-n2
    a=2*np.cos(np.pi*(.5+eta-j*om)); S=np.sin(np.pi*(n1+n2-p)*om)
    A=2*abs(np.sin(np.pi*eta)); w=min(1,max(abs(f0e),A)); b2=1/w
    W=np.zeros_like(a)
    for jj,x in wj.items(): W[j==jj]=x
    V=a*S+W; V[j==0]=b2*(a*S+f0e)[j==0]
    bad=(np.abs(V)<k**-3.5)&(n1+n2!=p)
    return bad.sum(), bad[np.abs(j)<=R].sum()
mx={}
for trial in range(3000):
    k=int(rng.choice([20,40,80,160])); R=int(rng.integers(0,4)); p=int(rng.integers(-5,6)); eta=float(rng.choice([0,1e-12,1e-6,1e-3]))*rng.choice([-1,1])
    # adversarial w_j: potential vanishes at a chosen site of the line j
    wj={}
    for jj in range(-R,R+1):
        i0=int(rng.integers(-2*k,2*k)); i0+=(i0+jj+p)%2
        if jj: wj[jj]=-2*np.cos(np.pi*(.5+eta-jj*om))*np.sin(np.pi*i0*om)
    i0=2*int(rng.integers(1,k)); i0+=(i0+p)%2
    f0e=float(rng.choice([1e-9,1e-5,1e-2,.7,-2*np.sin(np.pi*eta)*0-2*np.cos(np.pi*(.5+eta))*np.sin(np.pi*i0*om)]))
    if max(abs(f0e),2*abs(np.sin(np.pi*eta)))<1e-13: f0e=1e-9
    t,s=count(k,R,p,eta,f0e,wj); assert t==s
    mx[R]=max(mx.get(R,0),s)
print('max #R_1 for R:',mx,' bound 4R+2:',{R:4*R+2 for R in mx})
def T(s,lam,k,p,eta,E,f,b2):
    I=np.arange(int(np.ceil(p/2-k)),int(np.floor(p/2+k))+1); n=len(I); n1,n2=[x.ravel() for x in np.meshgrid(I,I,indexing='ij')]; j=n1-n2
    ts=(-eta-p*om)/2; phi=.5+eta
    V=2*np.cos(np.pi*(phi-j*om))*np.cos(2*np.pi*(ts+s/2)+np.pi*(phi+(n1+n2)*om))
    F=np.array([f.get(int(x),0.) for x in j])
    B=np.where(j==0,np.sqrt(b2),1.)
    D=B*B*(V+F-E)
    M=np.diag(D); idx=np.arange(n*n).reshape(n,n)
    for (a,b) in ((idx[:-1,:].ravel(),idx[1:,:].ravel()),(idx[:,:-1].ravel(),idx[:,1:].ravel())):
        M[a,b]=M[b,a]=B[a]*B[b]/lam
    return M
lam=1e6; k=12; p=0; E=1e-9
for name,eta,f0,b2 in (('|E-f0|=lam^-1.5, eta=0 (allowed, alpha=1/2)',0.,E+lam**-1.5,lam**1.5),('E=f0, a=lam^-1.5 (allowed)',lam**-1.5/(2*np.pi),E,lam**1.5),('E=f0, eta=0 (inside the window), no weight',0.,E,1.),('E=f0, eta=0 (inside the window), weight lam^1.5',0.,E,lam**1.5)):
    f={0:f0,1:-2*np.cos(np.pi*(.5+eta-om))*np.sin(np.pi*3*om)+E}      # resonance on the line j=1
    ev=np.linalg.eigvalsh(T(0.,lam,k,p,eta,E,f,b2)); 
    r=[(np.abs(ev)<x).sum() for x in (1e-2,1e-3,1e-4,1e-6)]
    ss=np.concatenate([-np.logspace(-7,-3,15),np.logspace(-7,-3,15)])
    q=[1/np.abs(np.linalg.eigvalsh(T(s,lam,k,p,eta,E,f,b2))).min() for s in ss]
    print(name,'\n   # |ev(T(0))|<1e-2,1e-3,1e-4,1e-6:',r,' (2k+1=%d flat sites)'%(2*k+1),'\n   |s|*||T(s)^-1||: median %.3g max %.3g'%(np.median(np.abs(ss)*q),np.max(np.abs(ss)*q)),'  ||T(s)^-1|| at |s|=1e-3: %.3g'%q[-1])
