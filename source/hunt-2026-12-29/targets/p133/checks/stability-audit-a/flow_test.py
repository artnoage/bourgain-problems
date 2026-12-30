# T2/T4: linear flow, nonlinear solution constructed from tau=infinity, checks of (4.1), (5.6), decay
import numpy as np, sys, time
from waves import waves
N=8; kappa=N/2+0.75
n=8192; L=163.84; dx=2*L/n; x=-L+dx*np.arange(n); kf=np.fft.fftfreq(n,dx)*2*np.pi
y=dx*np.arange(n//2)                      # y>=0 part: x[n//2:]
dk=0.01; K=7.0; k=np.arange(dk,K+dk/2,dk)
t0=time.time(); W=waves(k,y); print('waves',time.time()-t0,'s',flush=True)
wy=np.full(len(y),dx); wy[0]=dx/2; wk=np.full(len(k),dk); wk[-1]=dk/2
Q=lambda s:3**0.25*np.cosh(2*np.minimum(np.abs(s),170))**-0.5
q=Q(x); w=1/np.cosh(np.minimum(2*np.abs(x),300))**2
def split(f):   # even, odd part on y>=0
    fp=f[n//2:]; fm=np.empty_like(fp); fm[0]=f[n//2]; fm[1:]=f[1:n//2][::-1]
    return (fp+fm)/2,(fp-fm)/2
def join(e,o):
    f=np.zeros(n,complex); f[n//2:]=e+o; f[1:n//2]=(e-o)[1:][::-1]; f[0]=0; return f
def F(f):
    e,o=split(f); return np.array([2*((g*wy)@W[s][0]-(np.conj(g)*wy)@W[s][1]) for s,g in (('+',e),('-',o))])
def G(h):
    r=[(W[s][0]@(hh*wk)+W[s][1]@(np.conj(hh)*wk))/np.pi for s,hh in zip('+-',h)]
    return join(*r)
nrm=lambda f:np.sqrt(np.sum(np.abs(f)**2)*dx)
# root space basis
def rho_():
    from scipy.sparse.linalg import LinearOperator,gmres
    m=2048; LL=dx*m/1.0; X=-LL/2+dx*np.arange(m); kk=np.fft.fftfreq(m,dx)*2*np.pi; inv=1/(1+kk**2)
    ww=1/np.cosh(2*X)**2
    Fm=np.fft.ifft(inv[:,None]*np.fft.fft(np.diag(15*ww),axis=0),axis=0).real
    rhs=np.fft.ifft(inv*np.fft.fft(X*X*Q(X))).real
    r=np.linalg.lstsq(np.eye(m)-Fm,rhs,rcond=1e-12)[0]; r=(r+np.roll(r[::-1],1))/2
    out=np.zeros(n); i0=n//2-m//2; out[i0:i0+m]=r; return out
rho=rho_(); dQ=-np.tanh(2*x)*q; LQ=q/2+x*dQ
B=[1j*q,dQ+0j,LQ+0j,1j*x*q,1j*x*x*q,rho+0j]
om=lambda f,g:np.sum((f*np.conj(g)).imag)*dx
Mo=np.array([[om(a,b) for b in B] for a in B])
def P0c(f): return np.linalg.solve(Mo.T,np.array([om(f,b) for b in B]))
def P0(f): return sum(c*b for c,b in zip(P0c(f),B))
# splitting, 4th order (Blanes-Moan-type via Yoshida)
g1=1/(2-2**(1/3)); g2=1-2*g1
def nls(v,tau0,tau1,dt,out=None,every=None):
    ns=int(round(abs(tau1-tau0)/dt)); s=np.sign(tau1-tau0)*abs(tau1-tau0)/ns
    cs=[g1/2,(g1+g2)/2,(g1+g2)/2,g1/2]; ds=[g1,g2,g1]
    ex=[np.exp(-1j*kf**2*c*s) for c in cs]; exj=np.exp(-1j*kf**2*(2*cs[0])*s)
    res=[]
    if out is not None: res.append((tau0,v.copy()))
    vh=np.fft.fft(v)*ex[0]
    for i in range(1,ns+1):
        for j in range(3):
            v=np.fft.ifft(vh); v=v*np.exp(1j*np.abs(v)**4*ds[j]*s); vh=np.fft.fft(v)
            if j<2: vh*=ex[j+1]
        if (every and i%every==0) or i==ns:
            v=np.fft.ifft(vh*ex[3]); 
            if out is not None: res.append((tau0+i*s,v.copy()))
            vh=np.fft.fft(v)*ex[0]
        else: vh*=exj
    return res if out is not None else v
def lin(eta,tau,dt):
    ns=int(round(tau/dt)); s=tau/ns
    c=9*w-1; d=6*w; al=-(c-d); be=c+d     # a'=al b, b'=be a
    def pot(e,h):
        g2_=al*be; r=np.sqrt(g2_.astype(complex)); ch=np.cosh(r*h).real; sh=np.where(np.abs(r)<1e-12,h,(np.sinh(r*h)/np.where(np.abs(r)<1e-12,1,r))).real
        a,b=e.real,e.imag; return (ch*a+sh*al*b)+1j*(ch*b+sh*be*a)
    cs=[g1/2,(g1+g2)/2,(g1+g2)/2,g1/2]; ds=[g1,g2,g1]
    ex=[np.exp(-1j*kf**2*c_*s) for c_ in cs]
    for i in range(ns):
        for j in range(3):
            eta=np.fft.ifft(np.fft.fft(eta)*ex[j]); eta=pot(eta,ds[j]*s)
        eta=np.fft.ifft(np.fft.fft(eta)*ex[3])
    return eta
