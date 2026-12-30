"""Normal forms (ii) disjoint circles -> concentric, (iii) equal circles (z small), sup over the Fourier coefficients."""
import numpy as np
n=2**20; t=np.arange(n)*2*np.pi/n
def sup(T,R,cut=None):
    F=.5*np.log(1+R*R-2*R*np.cos(t)+(1e-300 if R==1 else 0)); a=1.0
    if cut is not None:
        d=np.minimum(t,2*np.pi-t); x=np.clip((d-cut)/cut,0,1); a=x**3*(10-15*x+6*x*x)
    F=np.where(np.isfinite(F),F,0)
    return np.abs(np.fft.fft(a*np.exp(1j*T*F))).max()*2*np.pi/n
for R in (1.2,1.5,2,5):
    print("R=",R," T^{1/3} sup:",[round(sup(T,R)*T**(1/3),3) for T in (1e2,1e3,1e4,1e5)])
for z in (0,.001,.01,.03):
    print("equal circles, z=",z," T^{1/2} sup:",[round(sup(T,1+z,.4)*T**.5,3) for T in (1e2,1e3,1e4,1e5)])
