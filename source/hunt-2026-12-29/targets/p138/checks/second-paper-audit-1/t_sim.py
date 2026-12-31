# numerical illustration (not a proof): truncated NLS, variation of the actions in units a_n, and of E
import numpy as np, sys, time
def run(N,lam0,theta,coef,T,dt,ns=24,seed=1):
    rng=np.random.default_rng(seed)
    n=np.arange(-N,N+1); a=np.exp(-2*lam0-2*np.abs(n)**theta)
    u=(rng.normal(size=(ns,2*N+1))+1j*rng.normal(size=(ns,2*N+1)))/np.sqrt(2)*np.sqrt(a)
    deg=len(coef); L=1
    while L<(2*deg+2)*N+1: L*=2           # no aliasing for |u|^{2deg}u projected on |n|<=N
    idx=n% L; om=n**2
    def nl(uu):
        U=np.zeros((ns,L),complex); U[:,idx]=uu; f=np.fft.ifft(U,axis=1)*L
        y=np.abs(f)**2; g=np.zeros_like(y)
        for j,c in enumerate(coef): g+=c*y**(j+1)
        return np.fft.fft(g*f,axis=1)[:,idx]/L
    I0=np.abs(u)**2; E0=(I0/a).sum(1); mx=np.zeros((ns,2*N+1)); mE=np.zeros(ns)
    e1=np.exp(-1j*om*dt/2); steps=int(T/dt)
    for s in range(steps):   # integrating factor RK4
        k1=-1j*nl(u); k2=-1j*nl(e1*(u+dt/2*k1)); k3=-1j*nl(e1*u+dt/2*k2); k4=-1j*nl(e1*(e1*u+dt*k3))
        u=e1*e1*u+dt/6*(e1*e1*k1+2*e1*(k2+k3)+k4)
        if s%20==0:
            I=np.abs(u)**2; mx=np.maximum(mx,np.abs(I-I0)/a); mE=np.maximum(mE,np.abs((I/a).sum(1)-E0))
    M=np.abs(u)**2
    return np.median(mx.max(1)),mx.max(),np.median(mE),mE.max(),np.abs(M.sum(1)-I0.sum(1)).max()
for coef,name in [((1.0,),'f=y'),((1.0,1.0),'f=y+y^2'),((-1.0,1.0),'f=-y+y^2'),((-1.0,-1.0),'f=-y-y^2')]:
    for lam0 in (0.5,1.0,1.5,2.0):
        for N in (4,8,16):
            t=time.time(); r=run(N,lam0,0.5,coef,60.0,1.0/(4*N*N+40)*0.5 if N<16 else 6e-4)
            print(f'{name:10s} lam0={lam0} N={N:2d}: median over data of max_n,t |dI_n|/a_n = {r[0]:.4f}, max = {r[1]:.4f}; median sup_t|dE| = {r[2]:.4f}, max = {r[3]:.4f}; mass err {r[4]:.1e}  ({time.time()-t:.0f}s)',flush=True)
