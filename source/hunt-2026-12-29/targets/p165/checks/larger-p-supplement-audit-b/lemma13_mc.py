# Monte Carlo illustration of Lemma 13 on the lattice (explicit Euler, same noise) and of the pointwise version |phi1-phi2| <= C cosh(x)/cosh(r)
import numpy as np
rng=np.random.default_rng(7)
def run(p,L,n,r,tau,M,q2out):
    h=2*np.pi*L/n; x=(np.arange(n)-n//2)*h
    q1=np.ones(n); q2=np.where(np.abs(x)<=r,1.0,q2out)
    dt=0.2*h*h/(1+0.0); dt=min(dt,0.004)
    a=np.zeros((M,n),complex); b=np.zeros((M,n),complex)
    lap=lambda f:(np.roll(f,1,1)+np.roll(f,-1,1)-2*f)/h**2
    F=lambda f,q: f-lap(f)+q*np.abs(f)**(p-1)*f
    burn=int(8/dt); N=int(tau/dt); s=np.sqrt(2*dt/h)
    # independent burn-in from 0 (approximately stationary, spectral gap >= 1), then common noise
    for k in range(burn):
        z1=rng.normal(size=(M,n))+1j*rng.normal(size=(M,n)); z2=rng.normal(size=(M,n))+1j*rng.normal(size=(M,n))
        a+=-dt*F(a,q1)+s*z1; b+=-dt*F(b,q2)+s*z2
    for k in range(N):
        z=rng.normal(size=(M,n))+1j*rng.normal(size=(M,n))
        a+=-dt*F(a,q1)+s*z; b+=-dt*F(b,q2)+s*z
    w=np.abs(a-b); w0=np.exp(-0.5*np.sqrt(1+x**2))
    return x,(h*(w0*w**2).sum(1)).mean(),w.mean(0),(np.abs(a)**2).mean(),(np.abs(b)**2).mean()
for p in (3,7):
    for r in (2.0,4.0,6.0,8.0):
        x,D,w,ea,eb=run(p,4,100,r,12.0,150,0.0)
        i0=np.argmin(np.abs(x))
        print("p=%d r=%.0f: E int varpi0|phi1-phi2|^2 = %.3e  ratio to e^{-r/2} = %.4f ; E|phi1-phi2|(0) = %.2e, cosh bound 4/cosh(r) = %.2e ; E|phi|^2 = %.3f / %.3f"%(p,r,D,D/np.exp(-r/2),w[i0],4/np.cosh(r),ea,eb))
