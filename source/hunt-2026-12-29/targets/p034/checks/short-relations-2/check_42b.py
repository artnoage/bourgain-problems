"""Test of 4.2 (b).  For independent selection with probabilities q_m, m in I=(sqrt n,n], and 0<tau<=1:
   E exp(F_A(tau)) = int prod_m (1+q_m(e^{tau cos mx}-1)) dx            (exact identity, E0)
     <= e^{tau^2 Kd} int e^{tau Q} dx                                   (E1)
     <= e^{tau^2 Kd} (1+ tau^2/2 e^{tau Kd} int Q^2)                    (E2)
     <= e^{tau^2 Kd} (1+ tau^2/4 qmax Kd e^{tau Kd})                    (E3)
   with Kd = sum q_m.  Quadrature: trapezoidal rule with M points, checked by doubling M.
   The logarithm of the product is sum_m L(q_m, mx), L(q,t)=log(1+q(e^{tau cos t}-1)); its Fourier series in t is computed
   numerically, so that one FFT gives the values at all M points."""
import numpy as np, sys
from numpy.fft import irfft, rfft
rng=np.random.default_rng(20261231)
J=40
def cos_coeffs(vals_fun):           # cosine coefficients of an even 2pi-periodic function given by a function of cos t
    t=2*np.pi*np.arange(256)/256
    c=np.fft.rfft(vals_fun(np.cos(t)))/256
    c=c.real.copy(); c[1:]*=2
    return c[:J]
def sum_on_grid(ms,coef,M):         # sum_m sum_j coef[m,j] cos(j m x_t), x_t=2 pi t/M
    F=np.zeros(M)
    for j in range(coef.shape[1]):
        np.add.at(F,(ms*j)%M,coef[:,j])
    return np.fft.fft(F).real
def exact(ms,q,tau,M):
    t=2*np.pi*np.arange(256)/256
    V=np.log1p(q[:,None]*np.expm1(tau*np.cos(t))[None,:])
    C=np.fft.rfft(V,axis=1).real/256; C[:,1:]*=2
    S=sum_on_grid(ms,C[:,:J],M)
    return np.exp(S).mean()
def intQ(ms,q,tau,M):
    C=np.zeros((len(ms),2)); C[:,1]=q
    Q=sum_on_grid(ms,C,M)
    return np.exp(tau*Q).mean(), (Q**2).mean(), np.abs(Q).max()
def FA(A,tau,M):
    F=np.zeros(M); np.add.at(F,A%M,1.0)
    return np.log(np.exp(tau*np.fft.fft(F).real).mean())
def run(n,prof,Kd,taus,samples=400):
    lo=int(np.floor(np.sqrt(n)))+1
    ms=np.arange(lo,n+1); w=prof(ms.astype(float)); q=np.minimum(1,w*Kd/w.sum())
    if q.max()>0.999: print('  (some q=1)',end='')
    S=q.sum(); M=1<<int(np.ceil(np.log2(64*n)))
    out=[]
    A_s=[ms[rng.random(len(ms))<q] for _ in range(samples)]
    for tau in taus:
        e0=exact(ms,q,tau,M); e0b=exact(ms,q,tau,2*M)
        eq,q2,qi=intQ(ms,q,tau,M)
        e1=np.exp(tau**2*S)*eq; e2=np.exp(tau**2*S)*(1+tau**2/2*np.exp(tau*S)*q2)
        e3=np.exp(tau**2*S)*(1+tau**2/4*q.max()*S*np.exp(tau*S))
        Ms=1<<int(np.ceil(np.log2(16*n)))
        f=np.array([FA(A,tau,Ms) for A in A_s])
        thr=np.log(16)+tau**2*S
        ok=(e0<=e1*(1+1e-12)) and (e1<=e2*(1+1e-12)) and (e2<=e3*(1+1e-12))
        out.append((tau,e0,abs(e0b/e0-1),e1,e2,e3,ok,np.exp(f).mean(),np.exp(f).std()/np.sqrt(samples),f.max(),thr,(f<=thr).mean()))
    print(f'n={n} Kd={S:.2f} qmax={q.max():.4g} int Q^2={q2:.4g} (=half sum q^2 {0.5*(q**2).sum():.4g}) sup|Q|={qi:.3f}<=Kd')
    for o in out:
        print('  tau=%.3f E0=%.6g (quad.err %.1e) E1=%.6g E2=%.6g E3=%.6g chain %s | sample mean e^F %.5g +- %.2g, max F=%.3f, threshold log16+tau^2Kd=%.3f, P(F<=thr)=%.3f'%o)
flat=lambda m: np.ones_like(m); inv=lambda m: 1/m; root=lambda m: m**-0.5; dec=lambda m: m**-0.75
for n in (100,1000,10000,100000):
    L=np.log(n)
    for name,p in (('flat',flat),('m^-1/2',root),('m^-3/4',dec),('1/m',inv)):
        for mult in (1.0,3.0,8.0):
            if mult*L>0.6*len(range(int(n**.5)+1,n+1)): continue
            print(name,'mult',mult,end=' ')
            run(n,p,mult*L,(0.05,0.2,0.5,1.0),samples=200 if n<100000 else 40)
