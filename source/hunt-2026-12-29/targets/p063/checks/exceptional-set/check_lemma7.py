# illustration of Lemma 7 / Lemma 8 on the circle R/Z: alternating maximisation of
# | int int gamma(y) f(z+b(y)) g(z) h(z-y) dy dz |, unit f,g,h
import numpy as np
from numpy.fft import fft,ifft
rng=np.random.default_rng(0)
def run(p,pp,mult,shifts,t,starts=6,iters=150):
    ncoarse=pp; q=ncoarse*mult; M=q*p           # y,z grid with M points
    V=(np.arange(p)**2)%p
    u=np.exp(2j*np.pi*t*V/p); mu=u.mean(); G=u-mu
    y=np.arange(M); gam=G[y%p]                  # period p grid points = 1/q
    cell=y//(M//ncoarse)
    rho=[np.where(cell==c,gam,0) for c in range(ncoarse)]
    Frho=[fft(r) for r in rho]                  # rho_c hat
    F=np.fft.fft(G); R=np.fft.ifft(abs(F)**2)/p # autocorrelation (already centred)
    eta=abs(R[1:]).max()
    # kappa: q*beta mod 1 = shifts/p ; closed arcs of half length 1/p
    sh=np.array(shifts)%p; cnt=np.bincount(sh,minlength=p)
    kap=max(cnt[(i-1)%p]+cnt[i]+cnt[(i+1)%p] for i in range(p))/ncoarse
    norm=lambda a:a/np.sqrt(np.mean(abs(a)**2))
    best=0
    for s in range(starts):
        if s==0:
            f=np.zeros(M,complex); f[(y%p)<=2]=1; g=np.zeros(M,complex); g[(y%p)==0]=1
        else:
            f=rng.normal(size=M)+1j*rng.normal(size=M); g=rng.normal(size=M)+1j*rng.normal(size=M)
        f=norm(f);g=norm(g)
        for it in range(iters):
            # T(x)=int gamma(y) f(x+y+b) g(x+y) dy = sum_c corr
            T=np.zeros(M,complex)
            for c in range(ncoarse):
                Gc=np.roll(f,-shifts[c])*g
                T+=ifft(fft(Gc)*np.conj(fft(np.conj(rho[c]))))/M
            val=np.sqrt(np.mean(abs(T)**2)); h=norm(np.conj(T))
            # K_c(z)=int rho_c(y) h(z-y) dy
            K=[ifft(Frho[c]*fft(h))/M for c in range(ncoarse)]
            g=norm(np.conj(sum(np.roll(f,-shifts[c])*K[c] for c in range(ncoarse))))
            f=norm(np.conj(sum(np.roll(g*K[c],shifts[c]) for c in range(ncoarse))))
        best=max(best,val)
    sig=np.sqrt(1-abs(mu)**2)
    print(f'p={p} p\'={pp} q={q} t={t}: sigma={sig:.3f} found N>={best:.3f}  eta={eta:.3f} kappa={kap:.3f} (eta+3kappa)^.5={np.sqrt(eta+3*kap):.3f}')
for p,pp in [(13,13),(31,31),(61,61)]:
    run(p,pp,3,[0]*pp,1.0,starts=2,iters=60)
    run(p,pp,3,[(i*i)%pp for i in range(pp)],1.0,starts=4,iters=100)
    run(p,pp,3,[i for i in range(pp)],1.0,starts=4,iters=100)
