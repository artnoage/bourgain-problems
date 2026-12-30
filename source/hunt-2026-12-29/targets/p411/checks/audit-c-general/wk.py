# test of  F_u(t,w) = int <d0, exp(itH_x) d0> dx :  F(t,0)=J0(2t) int e^{itu},  d^2/dw^2 F(t,0) = -(t^3/6) J1(2t) int u'^2 e^{itu}
import numpy as np
from scipy.special import jv
from scipy.linalg import eigh_tridiagonal
rng=np.random.default_rng(5)
a=rng.normal(size=3)*np.array([1,.5,.3]); ph=rng.uniform(0,2*np.pi,3)
u=lambda x: sum(a[k]*np.cos(2*np.pi*(k+1)*x+ph[k]) for k in range(3))
du=lambda x: sum(-2*np.pi*(k+1)*a[k]*np.sin(2*np.pi*(k+1)*x+ph[k]) for k in range(3))
N=30; n=np.arange(-N,N+1); X=np.arange(200)/200
def F(ts,w):
    s=np.zeros(len(ts),complex)
    for x in X:
        e,V=eigh_tridiagonal(u(x+n*w),np.ones(2*N))
        s+=(np.exp(1j*np.outer(ts,e))@(V[N]**2))
    return s/len(X)
ts=np.array([0.4,1.0,1.7,2.5,3.3])
F0=F(ts,0.0); xx=np.arange(4000)/4000
print('F(t,0) error', np.abs(F0-jv(0,2*ts)*np.array([np.mean(np.exp(1j*t*u(xx))) for t in ts])).max())
h=2e-3
D=lambda h: 2*(F(ts,h)-F0)/h**2
d=(4*D(h/2)-D(h))/3
ex=np.array([-(t**3/6)*jv(1,2*t)*np.mean(du(xx)**2*np.exp(1j*t*u(xx))) for t in ts])
for t,p,q in zip(ts,d,ex): print(t,p,q,abs(p-q)/abs(q))
