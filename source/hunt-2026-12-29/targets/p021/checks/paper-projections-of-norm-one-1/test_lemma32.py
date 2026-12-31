# Numerical test of estimates (3.4), (3.5) of Lemma 3.2 on the level of v (main term), k=1 (j,l in {1,2}), Q=5>4k.
# S f = u f + w f(e^{it} z) + conv(f, p) with ||S|| <= 1;  predicted diagonal value: c = u(0) (atoms on the diagonal only).
import numpy as np
rng=np.random.default_rng(1)
def run(L,d,B,n,trials=60):
    N=n; th=2*np.pi*np.arange(N)/N; z=np.exp(1j*th)
    freq=np.fft.fftfreq(N,1/N)
    seg=(np.arange(N)*L)//N
    ind=np.array([(seg==s).astype(float) for s in range(L)])
    fej=np.clip(1-np.abs(freq)/(d+1),0,None)
    g=np.real(np.fft.ifft(np.fft.fft(ind,axis=1)*fej,axis=1))
    delta=np.sum(np.sqrt(np.mean((g-ind)**2,axis=1)))
    Phi=(d+1)*2**np.arange(B)
    u=0.25*(1+z)               # u(0)=1/4, |u|<=1/2
    wfun=0.25*z**3
    shift=N//7
    # convolution with an L^1 density of norm 1/4: analytic multiplier r^|n|/4
    mult=0.25*0.97**np.abs(freq)
    def S(f):
        F=np.fft.fft(f)
        return u*f+wfun*np.roll(f,-shift)+np.fft.ifft(F*mult)
    out={}
    dev={(j,l):[] for j in (1,2) for l in (1,2)}
    for _ in range(trials):
        al=np.exp(2j*np.pi*rng.integers(0,5,L)/5); ns=rng.choice(Phi,L)
        beta=rng.integers(0,N)
        X={}; V={}
        for j in (1,2):
            X[j]=sum(al[s]**j*g[s]*z**(j*ns[s]) for s in range(L))
            V[j]=sum(al[s]**j*ind[s]*z**(j*ns[s]) for s in range(L))
            X[j]=np.roll(X[j],-beta); V[j]=np.roll(V[j],-beta)
        for j in (1,2):
            SX=S(X[j])
            for l in (1,2):
                val=np.mean(SX*np.conj(V[l]))
                dev[(j,l)].append(abs(val-(0.25 if j==l else 0)))
    return delta,{k:float(np.mean(v)) for k,v in dev.items()}
for L,d,B,n in ((8,64,5,2**14),(16,256,5,2**15),(32,1024,4,2**16),(64,4096,3,2**18)):
    dl,r=run(L,d,B,n,trials=40 if L<64 else 12)
    print(f"L={L:3d} d={d:5d} delta={dl:.3f} L^-1/2={L**-.5:.3f}  mean|dev| (1,1)={r[(1,1)]:.4f} (2,2)={r[(2,2)]:.4f} (1,2)={r[(1,2)]:.4f} (2,1)={r[(2,1)]:.4f}")
