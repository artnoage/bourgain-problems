# T7: first state (Lemma 6.1 (1)) for p=101: exact disjointness of the spectra of Q_0,H_0, sup of the active part,
# and the conserved flux  int x d_t y = - int Q_K dH_K = -pi/8  (consistency check (f) of the report).
import numpy as np
from scipy.optimize import brentq
p=101; N=p*2**16; iota=1/(400*p); t=(np.arange(N)/N+.5)%1-.5
def step(s):
    s=np.clip(s,0,1); g=lambda v: np.where(v>0,np.exp(-1/np.maximum(v,1e-12)),0.); return g(s)/(g(s)+g(1-s))
def bplus(s,w):   # s in [0,1]: 0 -> 3pi/4 -> pi/2 ; w = position of the descent
    return 0.75*np.pi*step((s-.05)/.25)-0.25*np.pi*step((s-w)/.1)
S=np.linspace(0,1,200001)
fun=lambda w: np.trapezoid(np.sin(2*bplus(S,w)),S)
w=brentq(fun,.12,.88); c0,c1,c2,c3=-iota/4,0,iota/4,iota/2
b=np.where(t<c1,-np.pi/2*step((c1-.05*iota/4-t)/(.9*iota/4)),bplus((t-c1)/(c2-c1),w))
QK=np.where((t>=c0)&(t<=c2),np.cos(b),0.); HK=np.where((t>=c1)&(t<=c2),.5*np.sin(b),0.)
HK=np.where((t>c2)&(t<=c3),.5,HK); HK=np.where((t>c3)&(t<=.75*iota),.5*(1-step((t-c3)/(.25*iota))),HK)
n=np.fft.fftfreq(N,1/N).round().astype(int)
qr=np.zeros(p,int); qr[[(i*i)%p for i in range(1,p)]]=1
sg=np.where(n%p==0,1,2*qr[n%p]-1)
F=np.fft.fft; I=lambda z: np.fft.ifft(z).real
Q0=I((1+sg)*F(QK))/(1+1/p); H0=I((1-sg)*F(HK))/(1-1/p)
x,y=Q0-QK,H0-HK
fq,fh=F(Q0)/N,F(H0)/N
d=lambda f: I(2j*np.pi*n*(np.abs(n)<N/2)*F(f))
print('p',p,'grid',N,'grid points per iota',N*iota)
print('int Q_K H_K = %.2e (claim 0);  int Q_K dH_K = %.6f (pi/8 = %.6f)'%((QK*HK).mean(),(QK*d(HK)).mean(),np.pi/8))
print('max |qhat hhat| = %.1e;  sup|x|=%.4f sup|y|=%.4f, bound 2/sqrt(p)=%.4f; sup of |x|+|y| on |t|<=1/(100p): %.1e'%(np.abs(fq*fh).max(),np.abs(x).max(),np.abs(y).max(),2/np.sqrt(p),(np.abs(x)+np.abs(y))[np.abs(t)<=1/(100*p)-2/N].max()))
print('int x y = %.2e (claim 0);  int x dy = %.6f (claim -pi/8 = %.6f);  int Q_0 dH_0 = %.1e (claim 0)'%((x*y).mean(),(x*d(y)).mean(),-np.pi/8,(Q0*d(H0)).mean()))
