# (h) Near resonance: G=[[1,del/2],[del/2,2^(2/3)]], quartet {0,p,q,p+q}, p=e1,q=e2, divisor Omega=2<Gp,q>=del.
# Full cubic NLS (16x16 modes, 4th order splitting), data of Prop. 8.1. Largest change of |u_0|^2 / eps^2 for t<=20/eps^2.
# Expected: O(1) if eps^2>>del (as on a torus with orthogonal frequencies), about 4*lam*eps^2/del*const if eps^2<<del.
import numpy as np
M=16; lam=1.0
k=np.fft.fftfreq(M,1/M); K1,K2=np.meshgrid(k,k,indexing='ij')
def run(eps,dl,Tfac=20.0,dt=0.05):
    om=K1**2+dl*K1*K2+2**(2/3)*K2**2
    a=np.zeros((M,M),complex); a[0,0]=a[1,0]=a[1,1]=eps; a[0,1]=1j*eps
    c=1/(2-2**(1/3)); w=[c,1-2*c,c]; T=Tfac/eps**2; n=int(T/dt)
    ph=[np.exp(-0.5j*om*dt*x) for x in w]; mx=0; m0=(abs(a)**2).sum(); a0=abs(a[0,0])**2
    for s in range(n):
        for x,p in zip(w,ph):
            u=np.fft.ifft2(a*p)*M*M; u*=np.exp(-1j*lam*abs(u)**2*dt*x); a=np.fft.fft2(u)/(M*M)*p
        d=abs(abs(a[0,0])**2-a0)
        if d>mx: mx=d
    return mx/eps**2, abs((abs(a)**2).sum()/m0-1)
print("  delta    eps    eps^2/delta   max change/eps^2   (max change/eps^2)/(eps^2/delta)   mass error")
for dl in (0.02,0.005):
    for eps in (0.2,0.1,0.05,0.025,0.0125):
        m,e=run(eps,dl); r=eps**2/dl
        print("%7.3f %7.4f %10.4f %16.5f %22.3f %22.1e"%(dl,eps,r,m,m/r,e),flush=True)
