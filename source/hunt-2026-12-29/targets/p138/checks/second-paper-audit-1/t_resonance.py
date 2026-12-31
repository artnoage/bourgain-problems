# illustration (no proof): data placed on the exact six-wave resonance 2e_{-1}+e_2-2e_1-e_{-2}, f=y+y^2, sup_t|dI|/I for sizes eps
import numpy as np, time
def run(eps,I,T,dt,ns,seed,coef=(1.0,1.0)):
    rng=np.random.default_rng(seed); N=3; n=np.arange(-N,N+1)
    u=eps*np.sqrt(np.array(I))*np.exp(2j*np.pi*rng.random((ns,2*N+1)))
    L=32; idx=n%L; om=n**2
    def nl(uu):
        U=np.zeros((ns,L),complex); U[:,idx]=uu; f=np.fft.ifft(U,axis=1)*L
        y=np.abs(f)**2; g=sum(c*y**(j+1) for j,c in enumerate(coef))
        return np.fft.fft(g*f,axis=1)[:,idx]/L
    I0=np.abs(u)**2; mx=np.zeros((ns,2*N+1)); e1=np.exp(-1j*om*dt/2)
    k=np.array([0,-1,2,0,-2,1,0]); smax=np.zeros(ns)
    for s in range(int(T/dt)):
        k1=-1j*nl(u); k2=-1j*nl(e1*(u+dt/2*k1)); k3=-1j*nl(e1*u+dt/2*k2); k4=-1j*nl(e1*(e1*u+dt*k3))
        u=e1*e1*u+dt/6*(e1*e1*k1+2*e1*(k2+k3)+k4)
        if s%50==0:
            d=np.abs(u)**2-I0; mx=np.maximum(mx,np.abs(d)/I0); smax=np.maximum(smax,np.abs(d@k)/10)
    return np.median(mx.max(1)),mx.max(),np.median(smax)/eps**2,smax.max()/eps**2
res=[.02,1.0,1.0,.05,.8,.6,.02]      # k.I = 2*1+.6-2*.8-1 = 0
off=[.02,1.0,1.0,.05,.4,.6,.02]      # k.I = .8
for eps in (0.28,0.2,0.14,0.1):
    for name,I in (('resonant',res),('non-resonant',off)):
        t=time.time(); r=run(eps,I,12/eps**3,1e-2,16,1)
        print(f'eps={eps} {name:12s} T={12/eps**3:7.0f}: sup|dI_n|/I_n median {r[0]:.4f} max {r[1]:.4f};  |s|/eps^2 median {r[2]:.5f} max {r[3]:.5f} ({time.time()-t:.0f}s)',flush=True)
