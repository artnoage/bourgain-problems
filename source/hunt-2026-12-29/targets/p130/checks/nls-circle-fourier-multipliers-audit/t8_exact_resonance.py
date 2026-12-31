# T8: what happens if (A.1) is violated by ONE exact four-wave resonance (example of the addendum:
# V_0=1/2, V_{+-1}=-1/2, V_n=0 otherwise, e=2), compared with V=0 and V with sup-inf<1.
# Strang splitting, FFT with 32 points, cubic NLS i u_t = L u + |u|^2 u, Gaussian data A<n>^{-M}, M=6 (illustration only).
import numpy as np, sys, time
rng=np.random.default_rng(5)
P=32; n=np.fft.fftfreq(P,1/P); br=np.maximum(1,np.abs(n))
def V_of(kind):
    V=np.zeros(P)
    if kind=='res': V[n==0]=.5; V[np.abs(n)==1]=-.5
    if kind=='near1': V[n==0]=.24; V[np.abs(n)==1]=-.24     # sup-inf=0.48<1
    if kind=='near2': V[n==0]=.45; V[np.abs(n)==1]=-.45     # sup-inf=0.9<1: d=0.2
    return V
def run(kind,A,gam,T,dt=0.02,M=6):
    L=n**2+V_of(kind)
    c=np.sqrt(A*br**(-float(M)))*gam; c=c.astype(complex)
    I0=np.abs(c)**2
    e1=np.exp(-1j*L*dt/2); e2=e1*e1
    c=e1*c; mx=np.zeros((gam.shape[0],P))
    steps=int(T/dt)
    for k in range(steps):
        u=np.fft.ifft(c,axis=1)*P
        u*=np.exp(-1j*dt*np.abs(u)**2)
        c=np.fft.fft(u,axis=1)/P
        if k%25==0:
            cc=e1*c
            mx=np.maximum(mx,np.abs(np.abs(cc)**2/I0-1))
        c=e2*c
    return mx
S=40
gam=(rng.normal(size=(S,P))+1j*rng.normal(size=(S,P)))/np.sqrt(2)
for A in (1e-2,1e-3):
    for kind in ('zero','near1','near2','res'):
        t0=time.time()
        T=30/A if A>5e-3 else 12/A
        mx=run(kind,A,gam,T)
        rel=mx[:,np.abs(n)<=3].max(axis=1)   # largest relative change of the actions of the modes |n|<=3
        q=np.quantile(rel,[.1,.5,.9])
        print(f'A={A:g} V={kind:6s} T={T:g}: sup_t|I_n(t)/I_n(0)-1|, |n|<=3: 10%,50%,90% quantiles over {S} data:',np.round(q,4),
              '| fraction of data with value >5 sqrt(A)=%.3f: %.2f'%(5*A**.5,(rel>5*A**.5).mean()),'| I_0 median %.3g'%np.median(mx[:,n==0]),'time %.0f'%(time.time()-t0),flush=True)
