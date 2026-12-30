# d=2 torus, iid scalar a in {lam,1}. Looks at L^d * moments of u=(I-T_k b)^{-1} S_k delta_0 e_1 near 0, and at L^{3d/2} * std of Z(0,0).
# Numerical illustration only; not used in the proof.
import numpy as np
rng=np.random.default_rng(0)
def run(N,L,lam,nsamp):
    p=2*np.pi*np.fft.fftfreq(N); P1,P2=np.meshgrid(p,p,indexing='ij')
    xi=np.stack([np.exp(1j*P1)-1,np.exp(1j*P2)-1]); mu=(abs(xi)**2).sum(0)
    mu_=np.where(mu<1e-14,1,mu); fac=np.where(mu<1e-14,0,(1-np.exp(-L*L*mu))/mu_)
    S=np.exp(-L*L*mu/2)
    def T(g):
        gh=np.fft.fft2(g,axes=(1,2)); s=(np.conj(xi)*gh).sum(0)*fac
        return np.fft.ifft2(xi*s,axes=(1,2)).real
    d0=np.zeros((2,N,N)); d0[0,0,0]=1
    s=np.fft.ifft2(np.fft.fft2(d0,axes=(1,2))*S,axes=(1,2)).real
    vals=[];z=[]
    for _ in range(nsamp):
        b=(1-lam)*(rng.random((N,N))<0.5)
        u=s.copy(); 
        for it in range(4000):
            un=s+T(b*u); 
            if np.abs(un-u).max()<1e-9*np.abs(s).max(): u=un;break
            u=un
        vals.append(np.sqrt((u**2).sum(0))[:max(2,L//2),:max(2,L//2)].ravel()*L**2); z.append((s*b*u).sum())
    v=np.concatenate(vals); z=np.array(z)
    return [ (v**p).mean()**(1/p) for p in (2,4,8)]+[v.max(), z.std()*L**3]
for lam in (0.1,):
    for L in (2,4,8,16):
        print('lam',lam,'L',L,' L^d*||u||_p (p=2,4,8), max, L^{3d/2} std Z(0,0):',np.round(run(max(48,10*L),L,lam,60 if L<16 else 30),3),flush=True)
