import numpy as np
def grid(N): return 2*np.pi*np.arange(N)/N
def ks(N): return np.fft.fftfreq(N,1/N)
def dx(u,m=1):
    N=len(u); return np.fft.ifft((1j*ks(N))**m*np.fft.fft(u))
def Pi(f):
    N=len(f); F=np.fft.fft(f); F[ks(N)<0]=0; return np.fft.ifft(F)
def mean(f): return np.mean(f)
def norm(f,p): return np.sqrt(np.mean(np.abs(dx(f,p))**2).real)
def dJk(u,v,co):
    a,b,c=co; D=lambda f,m: dx(f,m).real
    return mean(D(u,3)*D(v,3)+a*(v*D(u,2)**2+2*u*D(u,2)*D(v,2))+b*(2*u*v*D(u,1)**2+2*u**2*D(u,1)*D(v,1))+5*c*u**4*v).real
def Jk(u,co):
    D=lambda m: dx(u,m).real
    return mean(0.5*D(3)**2+co[0]*u*D(2)**2+co[1]*u**2*D(1)**2+co[2]*u**5)
def Jbo(u,p):
    w=Pi(u)
    for j in range(p): w=-1j*dx(w)-Pi(u*w)
    return np.mean(np.abs(w)**2)
def dJbo(u,v,p):
    w=Pi(u); wd=Pi(v)
    for j in range(p):
        wd=-1j*dx(wd)-Pi(v*w)-Pi(u*wd); w=-1j*dx(w)-Pi(u*w)
    return 2*np.mean(wd*np.conj(w)).real
