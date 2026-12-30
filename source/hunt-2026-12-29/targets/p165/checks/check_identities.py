# sanity check (not part of the proof): localized interaction Morawetz identity and normal form identity
import numpy as np
rng=np.random.default_rng(1)
p=5.2
n=4096; Lbox=12.0
x=np.linspace(-Lbox/2,Lbox/2,n,endpoint=False); dx=x[1]-x[0]
k=2*np.pi*np.fft.fftfreq(n,d=dx)
D=lambda f,m=1: np.fft.ifft((1j*k)**m*np.fft.fft(f))
def smooth():
    f=np.zeros(n,complex)
    for j in range(-12,13):
        f+= (rng.normal()+1j*rng.normal())*np.exp(2j*np.pi*j*x/Lbox)/(1+abs(j)/3)
    return f/3
v=smooth(); F=smooth()
def bump(x,a,b):
    # smooth cutoff =1 on |x|<a, 0 for |x|>b
    s=np.clip((np.abs(x)-a)/(b-a),0,1)
    def h(t): 
        out=np.zeros_like(t); m=t>0; out[m]=np.exp(-1/t[m]); return out
    return h(1-s)/(h(1-s)+h(s))
eta=bump(x,1.0,4.0)
def M(v):
    rho=np.abs(v)**2; j=np.imag(np.conj(v)*D(v))
    A=eta*rho; B=eta*j
    # int int sgn(y-x) A(x) B(y)
    cA=np.cumsum(A)*dx-0.5*A*dx
    tot=np.sum(A)*dx
    return np.sum(B*(2*cA-tot))*dx
def vt(v): return 1j*(D(v,2)-np.abs(v)**(p-1)*v-F)
h=1e-5
num=(M(v+h*vt(v))-M(v-h*vt(v)))/(2*h)
rho=np.abs(v)**2; rx=np.real(D(rho)); j=np.imag(np.conj(v)*D(v)); rxx=np.real(D(rho,2))
T=2*np.abs(D(v))**2-0.5*rxx+(p-1)/(p+1)*np.abs(v)**(p+1)
kap=2*(p-1)/(p+1)
G=-np.real(D(np.real(np.conj(v)*F)))+2*np.real(np.conj(D(v))*F)
e1=np.real(D(eta)); e2=np.real(D(eta**2,2))
def dbl(A,B):
    cA=np.cumsum(A)*dx-0.5*A*dx; tot=np.sum(A)*dx
    return np.sum(B*(2*cA-tot))*dx
I=lambda f: np.sum(f)*dx
rhs=I(eta**2*(2*rx**2+kap*np.abs(v)**(p+3)))-0.5*I(e2*rho**2)+2*dbl(e1*j,eta*j)+dbl(eta*rho,e1*T)+2*dbl(eta*np.imag(np.conj(v)*F),eta*j)+dbl(eta*rho,eta*G)
print('Morawetz: numeric d/dt',num,' formula',rhs)
# normal form
sig=1/(1+(x/2)**2)**5*bump(x,3,5.5)   # any smooth weight
Nn=20
def hf(lo,hi):
    f=np.zeros(n,complex)
    for jj in range(-hi,hi+1):
        if abs(jj)>=lo: f+=(rng.normal()+1j*rng.normal())*np.exp(2j*np.pi*jj*x/Lbox)
    return f/10
wh=hf(Nn,40); fh=hf(Nn,40); b=smooth(); bt=smooth()
def K(f):
    fh_=np.fft.fft(f); out=np.zeros(n,complex); m=np.abs(k)>1e-9; out[m]=-fh_[m]/k[m]**2; return np.fft.ifft(out)
def X(wh,b): return I(sig*b*np.conj(wh)*K(np.conj(wh)))
wht=1j*D(wh,2)-1j*fh
num=(X(wh+h*wht,b+h*bt)-X(wh-h*wht,b-h*bt))/(2*h)
W=K(np.conj(wh)); sb=sig*b
Err=I(sig*bt*np.conj(wh)*W)-1j*I((2*D(sb)*D(W)+D(sb,2)*W)*np.conj(wh))+1j*I(sb*np.conj(fh)*W)+1j*I(sb*np.conj(wh)*K(np.conj(fh)))
print('normal form: numeric',num,' formula',-2j*I(sb*np.conj(wh)**2)+Err)
