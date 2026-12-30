# Lemma 4.1 (two-dimensional periodic analogue on a fine grid, same proof): (i) equality-type bound, (ii), (iii), (iv)
import numpy as np
rng=np.random.default_rng(2)
n=96; Lx=60.0; h=Lx/n
x=(np.arange(n)-n/2)*h; X,Y=np.meshgrid(x,x,indexing='ij')
k=2*np.pi*np.fft.fftfreq(n,d=h); KX,KY=np.meshgrid(k,k,indexing='ij'); K2=KX**2+KY**2
def heat(fh,t): return fh*np.exp(-t*K2)
def r(fh): return np.fft.ifft2(fh).real
def bumps(m):
    u=np.zeros((n,n))
    for _ in range(m):
        c=rng.uniform(-12,12,size=2); w=rng.uniform(1.0,3.0); a=10**rng.uniform(-3,2)
        u+=a*np.exp(-((X-c[0])**2+(Y-c[1])**2)/w**2)
    return u
ts=np.exp(np.linspace(np.log(1e-3),np.log(200.),180)); dlt=np.log(ts[1]/ts[0])
res=[]
for trial in range(12):
    q=rng.uniform(1.05,1.95); u=bumps(rng.integers(1,4)); v=bumps(rng.integers(1,4)); uh=np.fft.fft2(u); vh=np.fft.fft2(v)
    I0=((u+v)**q).sum()*h*h; i1=i2=0; prev=None; mono=True
    Ss=[]
    for t in ts:
        ah=heat(uh,t); a=np.maximum(r(ah),1e-200); S=np.maximum(a+r(heat(vh,t)),1e-200)
        ax=r(1j*KX*ah); ay=r(1j*KY*ah); Sh=np.fft.fft2(S); Sx=r(1j*KX*Sh); Sy=r(1j*KY*Sh)
        ok=S>1e-12*S.max()
        g=(S[ok]**(q-2)*(Sx**2+Sy**2)[ok]).sum()*h*h; ga=(S[ok]**(q-2)*(ax**2+ay**2)[ok]).sum()*h*h
        i1+=g*t*dlt
        i2+=(S[ok]**q*(a[ok]/S[ok])**0.5*((ax**2+ay**2)[ok]/np.maximum(a[ok],1e-13*S.max())**2)*(a[ok]>1e-12*S.max())).sum()*h*h*t*dlt
        if prev is not None and ga>prev*(1+1e-6): mono=False
        prev=ga; Ss.append(S)
    step=round(np.log(2)/dlt)
    r3=[]
    for kk in (1,2,3,5,7):
        s=0
        for j in range(len(ts)-kk*step):
            A=Ss[j]; Bq=Ss[j+kk*step]; m=A<=0.5*Bq; s+=(Bq[m]**q).sum()*h*h*dlt
        r3.append(s/(kk**2*I0))
    res.append((q,i1*q*(q-1)/I0,i2/I0,max(r3),mono))
for z in res: print('q=%.2f  (i)*q(q-1): %.3f (<=1)  (ii) gamma=1/2: %.3f  (iii) max_k LHS/(k^2 int S0^q): %.3f  (iv) monotone: %s'%z)
