# As check_regularity.py (d=2, a in {lam,1} i.i.d., numerical illustration only), larger L, FFT with real transforms, several processes.
# Prints L^d*||u||_p (p=2,4,8) for u=(I-T_k b)^{-1}S_k delta_0 e_1 near 0, and L^{3d/2} * std of Z(0,0) with its standard error.
import numpy as np, sys
from multiprocessing import Pool
def job(a):
    N,L,lam,seed=a; rng=np.random.default_rng(seed)
    p=2*np.pi*np.fft.fftfreq(N); q=2*np.pi*np.fft.rfftfreq(N); P1,P2=np.meshgrid(p,q,indexing='ij')
    xi=np.stack([np.exp(1j*P1)-1,np.exp(1j*P2)-1]); mu=(abs(xi)**2).sum(0)
    fac=np.where(mu<1e-14,0,(1-np.exp(-L*L*mu))/np.where(mu<1e-14,1,mu))
    F=lambda g:np.fft.rfft2(g,axes=(1,2)); G=lambda h:np.fft.irfft2(h,s=(N,N),axes=(1,2))
    d0=np.zeros((2,N,N)); d0[0,0,0]=1; s=G(F(d0)*np.exp(-L*L*mu/2)); sc=np.abs(s).max()
    b=(1-lam)*(rng.random((N,N))<0.5); u=s.copy()
    for it in range(20000):
        h=F(b*u); un=s+G(xi*((np.conj(xi)*h).sum(0)*fac)); e=np.abs(un-u).max(); u=un
        if e<1e-7*sc*lam: break
    m=max(2,L//2)
    return (np.sqrt((u**2).sum(0))[:m,:m].ravel()*L**2, (s*b*u).sum()*L**3)
if __name__=='__main__':
    for lam in (0.1,0.03):
        for L,n in ((8,96),(16,96),(32,96),(64,48)):
            with Pool(5) as P: r=P.map(job,[(8*L,L,lam,1000*L+i) for i in range(n)])
            v=np.concatenate([x[0] for x in r]); z=np.array([x[1] for x in r])
            print('lam',lam,'L',L,'n',n,np.round([(v**p).mean()**(1/p) for p in (2,4,8)],3),'max',round(v.max(),3),'std',round(z.std(ddof=1),4),'+-',round(z.std(ddof=1)/np.sqrt(2*n),4),flush=True)
