# illustration of Theorem 2(b) on the time scale of the resonances of order six: T = 10 exp(3 lam0), N=3, theta=0.3 (no proof)
import numpy as np, time, sys
lam0=float(sys.argv[1]); dt=float(sys.argv[2]); ns=64; N=3; n=np.arange(-N,N+1); L=32; idx=n%L; om=n**2
a=np.exp(-2*lam0-2*np.abs(n)**0.3)
def run(coef,seed):
    rng=np.random.default_rng(seed)
    u=np.sqrt(a/2)*(rng.standard_normal((ns,2*N+1))+1j*rng.standard_normal((ns,2*N+1)))
    def nl(uu):
        U=np.zeros((ns,L),complex); U[:,idx]=uu; f=np.fft.ifft(U,axis=1)*L
        y=np.abs(f)**2; g=sum(c*y**(j+1) for j,c in enumerate(coef))
        return np.fft.fft(g*f,axis=1)[:,idx]/L
    I0=np.abs(u)**2; m0=I0.sum(1); T=10*np.exp(3*lam0); e1=np.exp(-1j*om*dt/2); e2=e1*e1
    mx=np.zeros((ns,2*N+1)); mE=np.zeros(ns); out=[]; marks=[T/100,T/10,T]; j=0
    for s in range(1,int(T/dt)+1):
        k1=-1j*nl(u); k2=-1j*nl(e1*(u+dt/2*k1)); k3=-1j*nl(e1*u+dt/2*k2); k4=-1j*nl(e1*(e1*u+dt*k3))
        u=e2*u+dt/6*(e2*k1+2*e1*(k2+k3)+k4)
        if s%20==0:
            d=(np.abs(u)**2-I0)/a; mx=np.maximum(mx,np.abs(d)); mE=np.maximum(mE,np.abs(d.sum(1)))
        while j<3 and s*dt>=marks[j]-dt:
            q=mx.max(1); out.append((marks[j],np.median(q),np.quantile(q,.9),(q>.25).mean(),np.median(mE),np.quantile(mE,.9))); j+=1
    return out,np.abs((np.abs(u)**2).sum(1)/m0-1).max()
for coef,name in (((1.0,1.0),'y+y^2'),((-1.0,1.0),'-y+y^2'),((1.0,),'y')):
    t=time.time(); o,err=run(coef,7)
    for r in o: print(f'f={name:7s} lam0={lam0} T={r[0]:8.0f}: max|dI|/a median {r[1]:.4f} 90% {r[2]:.4f} fraction>1/4 {r[3]:.3f}; sup|dE| median {r[4]:.4f} 90% {r[5]:.4f}',flush=True)
    print(f'   mass err {err:.0e} ({time.time()-t:.0f}s)',flush=True)
