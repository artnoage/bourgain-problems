# Section 10, Cai-Yu potentials: ell(E)=log|W_E|+const, a(E)=arg(W_E)/(2 pi)+const, W+b^2/W=2 lam+b E+2 i mu, |W|>b
import numpy as np
lam,mu,b=6.0,2.5,0.3
om=(np.sqrt(5)-1)/2
v=lambda z:(2*lam*np.cos(2*np.pi*z)+2*mu*np.sin(2*np.pi*z))/(1-b*np.cos(2*np.pi*z))
xx=np.linspace(0,1,2001); lo,hi=v(xx).min(),v(xx).max(); print("range of v",lo,hi)
ypole=np.arccosh(1/b)/(2*np.pi); print("height of the poles",ypole)
E=np.linspace(lo,hi,41).astype(complex)
def W(e,y,M=1024,it=400):
    x=np.arange(M)/M; k=np.fft.fftfreq(M,1/M)
    T=e[:,None]-v(x+1j*y)[None,:]; sh=np.exp(-2j*np.pi*k*om); tau=np.zeros_like(T)
    for _ in range(it):
        tau=np.fft.ifft(np.fft.fft(1/(T-tau),axis=1)*sh,axis=1)
    return -(T-tau)*np.exp(2j*np.pi*x)[None,:]
c=2*lam+b*E+2j*mu
R=np.sqrt(c*c/4-b*b+0j); w=c/2+R; w2=c/2-R; w=np.where(np.abs(w)>np.abs(w2),w,w2)
for y in (0.16,0.2,0.24):
    f=W(E,y); ph=np.unwrap(np.angle(f),axis=1); wind=np.abs(ph[:,-1]-ph[:,0]).max()/(2*np.pi)
    ell=np.log(np.abs(f)).mean(1)-2*np.pi*y; a=np.unwrap(ph.mean(1))/(2*np.pi)
    d1=ell-np.log(np.abs(w)); d2=a-np.unwrap(np.angle(w))/(2*np.pi)
    print("y",y,"winding dev",wind,"spread of ell-log|W|:",np.ptp(d1),"spread of a-arg W/(2pi):",np.ptp(d2)," range of a:",np.ptp(a))
