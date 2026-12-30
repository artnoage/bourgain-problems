# Does the regular part z itself become large (backward in time)?  d=1, z* = 0.05 x^10 exp(-x^2)(1+0.4x+0.5i sin x)
import numpy as np, sys, scipy.fft as sf
def run(nx,dtm,A=0.05,prof='gen',tend=-0.1,Lx=40.0):
    x=(np.arange(nx)-nx//2)*(2*Lx/nx); kx=2*np.pi*np.fft.fftfreq(nx,2*Lx/nx)
    z=A*x**10*np.exp(-x**2)*((1+0.4*x+0.5j*np.sin(x)) if prof=='gen' else 1+0j)
    dx=x[1]-x[0]
    E0=0.5*(np.abs(np.fft.ifft(1j*kx*np.fft.fft(z)))**2).sum()*dx-(np.abs(z)**6).sum()*dx/6
    print('nx',nx,'dt',dtm,'mass',(abs(z)**2).sum()*dx,'energy',E0,flush=True)
    d=-dtm; E=np.exp(-1j*kx**2*d/2); E2=E*E
    Nl=lambda h:(lambda u: sf.fft(1j*np.abs(u)**4*u,workers=2))(sf.ifft(h,workers=2))
    h=sf.fft(z.astype(complex)); t=0.0; k=0
    while t>tend:
        a=Nl(h); b=Nl(E*(h+d/2*a)); c=Nl(E*h+d/2*b); e=Nl(E2*h+d*E*c)
        h=E2*h+d/6*(E2*a+2*E*(b+c)+e); t+=d; k+=1
        if k%int(round(0.005/dtm))==0:
            u=sf.ifft(h); m=abs(u).max(); print('  t %.4f tau %.2f max|z| %.4f at x=%.3f  mass %.10f'%(t,-1/t-1,m,x[abs(u).argmax()],(abs(u)**2).sum()*dx),flush=True)
            if not np.isfinite(m) or m>60: break
run(16384,1e-5); run(32768,5e-6)
