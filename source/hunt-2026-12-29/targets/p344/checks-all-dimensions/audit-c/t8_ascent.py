# Search for bad coefficients in Theorem B / Corollary D (evidence only).
# F(x,t) = prod_{i<=m} W(x_i,t), W(x,t)=sum_{k<N} a_k e(kx+k^2 t):  int |F|^p = int ( int |W|^p dx )^m dt.
# The functional is convex in a, so the iteration "maximise the linearisation over the unit ball of l^r" is monotone.
import numpy as np, sys, time
try:
    import scipy.fft as sf
    fft=lambda A: sf.fft(A,axis=1,workers=-1); ifft=lambda A: sf.ifft(A,axis=1,workers=-1)
except Exception:
    fft=lambda A: np.fft.fft(A,axis=1); ifft=lambda A: np.fft.ifft(A,axis=1)

def setup(N,ox=4,ot=4):
    X=ox*N; T=ot*N*N+1          # +1: avoid sampling only at rationals with small denominators
    k=np.arange(N); t=np.arange(T)
    ph=np.exp(2j*np.pi*((k[None,:]**2*t[:,None])%T)/T)
    return X,T,k,ph

def phi_grad(a,N,p,m,S,grad=True):
    X,T,k,ph=S
    A=np.zeros((T,X),complex); A[:,:N]=ph*a[None,:]
    W=ifft(A)*X
    ab=np.abs(W); I=(ab**p).mean(1)
    val=(I**m).mean()
    if not grad: return val,None
    G=(I**(m-1))[:,None]*np.where(ab>0,ab**(p-2),0)*W
    g=(fft(G)[:,:N]/X*np.conj(ph)).mean(0)
    return val,g

def ball(g,r):
    s=np.where(np.abs(g)>0,g/np.maximum(np.abs(g),1e-300),1)
    if r==np.inf: return s
    rp=r/(r-1.); b=np.abs(g)**(rp-1)*s
    return b/ (np.sum(np.abs(b)**r))**(1/r)

def norm(a,r): return np.max(np.abs(a)) if r==np.inf else np.sum(np.abs(a)**r)**(1/r)

def ascend(a,N,p,m,r,S,it=60,tol=1e-6):
    a=a/norm(a,r); last=0
    for _ in range(it):
        v,g=phi_grad(a,N,p,m,S)
        if v<last*(1-1e-9): print('not monotone',v,last)
        if v<last*(1+tol): break
        last=v; a=ball(g,r)
    v,_=phi_grad(a,N,p,m,S,False)
    return max(v,last),a

def starts(N,rng):
    k=np.arange(N)
    yield 'one',np.ones(N,complex)
    yield 'decay',(1+k)**-0.5+0j
    yield 'single',np.eye(N)[N//2]+1e-3*np.exp(2j*np.pi*rng.random(N))
    yield 'cantor',np.array([1.0 if '2' not in np.base_repr(j,3) else 1e-3 for j in k],complex)
    for s in range(3): yield 'rand%d'%s,np.exp(2j*np.pi*rng.random(N))
    for s in range(2): yield 'gauss%d'%s,(rng.normal(size=N)+1j*rng.normal(size=N))

if __name__=='__main__':
    m=int(sys.argv[1]); ps=[float(x) for x in sys.argv[2].split(',')]; Ns=[int(x) for x in sys.argv[3].split(',')]
    rs=[np.inf if x=='inf' else float(x) for x in sys.argv[4].split(',')]; it=int(sys.argv[5])
    for N in Ns:
        S=setup(N)
        for p in ps:
            for r in rs:
                rng=np.random.default_rng(1); best=(0,'')
                t0=time.time(); allv=[]
                for name,a in starts(N,rng):
                    if len(sys.argv)>6 and name not in sys.argv[6].split(','): continue
                    v,_=ascend(a,N,p,m,r,S,it)
                    ratio=v**(1/p)/(N**(m*(0.5-(0 if r==np.inf else 1/r))))   # |a|_r=1 in each factor
                    allv.append((name,round(ratio,4)))
                    if ratio>best[0]: best=(ratio,name)
                one=phi_grad(np.ones(N,complex)/norm(np.ones(N),r),N,p,m,S,False)[0]**(1/p)/(N**(m*(0.5-(0 if r==np.inf else 1/r))))
                print(f'm={m} N={N} p={p} r={r} ratio(a=1)={one:.4f} best={best[0]:.4f} ({best[1]})  {time.time()-t0:.0f}s',allv,flush=True)
