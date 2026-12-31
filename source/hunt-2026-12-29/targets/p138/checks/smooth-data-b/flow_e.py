# sanity check (evidence only) of the flow statement of S.6 for both signs of f'(0): split-step for i u_t = |d_x|^e u + V*u + sg*|u|^2 u, small data, norm of H^{e/2}
import numpy as np
def run(e,sg,vmax,r0,T=50.0,dt=2e-3,N=64,seed=0):
    rng=np.random.default_rng(seed)
    n=np.fft.fftfreq(N,1/N); V=rng.uniform(-vmax,vmax,N)
    L=np.abs(n)**e+V; w=np.maximum(1,np.abs(n))**e
    c=(rng.normal(size=N)+1j*rng.normal(size=N))*np.exp(-0.7*np.abs(n)); c*=r0/np.sqrt((w*abs(c)**2).sum())
    E=np.exp(-1j*L*dt/2); mx=0
    for k in range(int(T/dt)):
        c=E*c; u=np.fft.ifft(c)*N; u=u*np.exp(-1j*sg*abs(u)**2*dt); c=E*np.fft.fft(u)/N
        if k%50==0: mx=max(mx,np.sqrt((w*abs(c)**2).sum()))
    return mx/r0
for e in (2,2.5,4):
    for sg in (1,-1):
        print('e',e,'sign',sg,'max_t |u|_{H^{e/2}}/|u(0)| =',round(run(e,sg,0.4,0.1),4),' with |V|<=3:',round(run(e,sg,3.0,0.1),4))
