# (4.3): b(q a(z^j)) -> c0 z^j,  a(g)=g(h_w), b(x)(u)=sum_l v_l u^l int x conj(h_w)^l P_w dm.
# after the change of variables zeta = kappa_w(v):  int x conj(h_w)^l P_w dm = int x(kappa_w(v)) conj(v)^l dm(v)
import numpy as np
from mpmath import mp
k=4
v=lambda l: 1.0 if l<=k else 2-l/k
N=2**16
u=np.exp(2j*np.pi*(np.arange(N)+0.5)/N)
kap=lambda w,x:(x+w)/(1+np.conj(w)*x)
qs={"q=z(1+z)/2 at zeta0=1 (c0=1)":(lambda z:z*(1+z)/2,1.0,1.0),
    "q=singular inner exp(-(1-z)/(1+z)) at zeta0=1 (c0=1)":(lambda z:np.exp(-(1-z)/(1+z)),1.0,1.0),
    "q=(z-1) at zeta0=i (c0=i-1)":(lambda z:z-1,1j,1j-1)}
for name,(q,z0,c0) in qs.items():
    for r in [0.9,0.99,0.999,0.9999]:
        w=r*z0
        qq=q(kap(w,u))
        M=np.zeros((2*k+1,k+1),complex)
        for j in range(k+1):
            for l in range(2*k+1):
                M[l,j]=v(l)*np.mean(qq*u**(j-l))
        T=np.zeros_like(M)
        for j in range(k+1): T[j,j]=c0
        print(name,"r=",r," sum|error coeff| =",np.abs(M-T).sum())
