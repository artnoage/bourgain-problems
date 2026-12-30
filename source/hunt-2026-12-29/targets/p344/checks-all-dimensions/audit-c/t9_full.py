# As t8, but general (not product) coefficients a_k, k in [N]^3, n=4.  F(x,t)=sum a_k e(k.x+|k|^2 t).  Evidence only.
import numpy as np, sys, time
import scipy.fft as sf
def setup(N,ox=3,ot=3):
    X=ox*N+1; T=ot*(3*(N-1)**2)+1
    k=np.arange(N); q=(k[:,None,None]**2+k[None,:,None]**2+k[None,None,:]**2)
    return X,T,q
def vg(a,N,p,S,grad=True):
    X,T,q=S; val=0.; g=np.zeros((N,N,N),complex)
    for t in range(T):
        ph=np.exp(2j*np.pi*((q*t)%T)/T)
        A=np.zeros((X,X,X),complex); A[:N,:N,:N]=a*ph
        W=sf.ifftn(A,workers=4)*X**3; ab=np.abs(W)
        val+=(ab**p).mean()
        if grad:
            G=np.where(ab>0,ab**(p-2),0)*W
            g+=(sf.fftn(G,workers=4)[:N,:N,:N]/X**3)*np.conj(ph)
    return val/T,g/T
def ball(g,r):
    s=np.where(np.abs(g)>0,g/np.maximum(np.abs(g),1e-300),1)
    if r==np.inf: return s
    rp=r/(r-1.); b=np.abs(g)**(rp-1)*s; return b/(np.sum(np.abs(b)**r))**(1/r)
def norm(a,r): return np.max(np.abs(a)) if r==np.inf else np.sum(np.abs(a)**r)**(1/r)
def ascend(a,N,p,r,S,it):
    a=a/norm(a,r); last=0
    for _ in range(it):
        v,g=vg(a,N,p,S)
        if v<last*(1+1e-6): break
        last=v; a=ball(g,r)
    return max(last,vg(a,N,p,S,False)[0])
rng=np.random.default_rng(5)
for N in [int(x) for x in sys.argv[1].split(',')]:
    S=setup(N)
    for p in (3.0,3.2):
        for r in (np.inf,2.0):
            t0=time.time(); f=1/(N**(3*(0.5-(0 if r==np.inf else 1/r)))); out=[]
            k=np.arange(N); one=np.ones((N,N,N),complex)
            plane=one*0.05; plane[0,:,:]=1
            sph=np.where((S[2]%3)==0,1.0,0.05)+0j
            st=[('one',one),('plane',plane),('sphere',sph)]+[('rand%d'%i,np.exp(2j*np.pi*rng.random((N,N,N)))) for i in range(3)]+[('sparse%d'%i,(rng.random((N,N,N))<0.15)+0.02+0j) for i in range(2)]
            for name,a in st: out.append((name,round(ascend(a,N,p,r,S,int(sys.argv[2]))**(1/p)*f,4)))
            print(f'full n=4 N={N} p={p} r={r} best={max(v for _,v in out):.4f} {time.time()-t0:.0f}s',[(a,float(b)) for a,b in out],flush=True)
