"""Steps inside the proof of (2.1), and the whole construction of Section 2, on examples."""
import numpy as np, math, itertools
rng=np.random.default_rng(4)
print('1. rho_omega by enumeration of all S against the Fourier coefficients of Phi_omega; sum rho^2 = int Phi^2; Bonami step; mean over omega against the bound')
for A in ([1,2,3,4,5,6,7,8],[3,5,8,13,21,34],[1,2,3,5,7,11,13]):
    A=np.array(A); M=512; x=2*np.pi*np.arange(M)/M; th1=0.95; th=th1/(math.sqrt(3)*math.e)
    F=math.log(np.exp(th1**2*sum(np.cos(a*x) for a in A)).mean()); tot=0; N=40; err=0; bon=0
    for it in range(N):
        om=rng.random(len(A))*2*np.pi; H=np.array([np.cos(a*x+o) for a,o in zip(A,om)])
        Phi=np.array([np.prod(1+th1**2*np.roll(H,-u,axis=1)*H,axis=0).mean() for u in range(M)])
        rhoF=np.fft.fft(Phi)/M; tot+=(Phi**2).mean()/N
        if it<3:
            subs=[S for r in range(len(A)+1) for S in itertools.combinations(range(len(A)),r)]
            cs=np.array([np.fft.fft(np.prod(H[list(S)],axis=0) if S else np.ones(M))/M for S in subs]); sz=np.array([len(S) for S in subs])
            rho=(th1**(2*sz)[:,None]*np.abs(cs)**2).sum(0); err=max(err,np.abs(rho-rhoF).max(),abs((rho**2).sum()-(Phi**2).mean()))
            # E_eps |f^>|^4 exactly over all sign vectors
            eps=np.array(list(itertools.product((-1,1),repeat=len(A)))); es=np.array([np.prod(eps[:,list(S)],axis=1) if S else np.ones(len(eps)) for S in subs]).T
            for k in (0,1,2):
                w=np.where(sz>k,th**sz,0.0); f=(es*w)@cs; m4=(np.abs(f)**4).mean(0); mid=((sz>k)[:,None]*((th1/math.e)**(2*sz))[:,None]*np.abs(cs)**2).sum(0)**2
                good=(m4<=mid*(1+1e-9)+1e-30).all() and (mid<=math.exp(-4*k)*rho**2*(1+1e-9)+1e-30).all(); bon+=not good
    print(f'   A={list(A)}: max error of the identities {err:.1e}; violations of the Bonami step {bon}; E sum rho^2 = {tot:.4f} <= {math.exp(F+th1**4*len(A)/4):.4f}')
print('2. The construction on random sets A in (sqrt n,n] with sum q = K log n: int Re p dnu/||p||, max |nu^(chi)| for chi!=0, 1/2 theta')
def constr(n,K,kap,prof,N=6):
    lo=math.isqrt(n)+1; ms=np.arange(lo,n+1); w=prof(ms.astype(float)); q=np.minimum(1,w*K*math.log(n)/w.sum())
    res=[]
    for _ in range(N):
        A=ms[rng.random(len(ms))<q]; Kd=len(A)/math.log(n); th=kap*(Kd)**-0.5; M=1<<int(math.ceil(math.log2(max(64*n,2*A.sum()))))
        M=min(M,1<<23); x=2*np.pi*np.arange(M)/M; om=rng.random(len(A))*2*np.pi; ep=rng.choice([-1.,1.],len(A)); lg=np.zeros(M)
        P=np.zeros(M,complex); P[A]=ep*np.exp(1j*om); p=np.fft.ifft(P)*M
        for a,o,s in zip(A,om,ep): lg+=np.log1p(th*s*np.cos(a*x+o))
        R=np.exp(lg); Z=R.mean(); nu=np.fft.fft(R/Z)/M; nu[0]=0
        res.append(((p*R).mean().real/Z/np.abs(p).max(),np.abs(nu).max(),th,Z,len(A)))
    r=np.array(res); print(f'   n={n} K={K} kappa={kap}: |A|~{r[:,4].mean():.0f}  int/||p|| min {r[:,0].min():.3f} mean {r[:,0].mean():.3f};  max|nu^| {r[:,1].max():.3f};  theta/2 {r[:,2].mean()/2:.3f};  Z in [{r[:,3].min():.4f},{r[:,3].max():.4f}]')
for n in (10**3,10**4,10**5):
    for K in (2,8,20):
        if K*math.log(n)>n/3: continue
        constr(n,K,0.9,lambda m:m**-0.5,6 if n<10**5 else 3)
