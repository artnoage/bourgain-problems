"""Why both halves of (10.1) and the place of the absolute value matter.  X_0 with E(n)_{ss'} = w_s(n) w~_{s'}(n) is isomorphic to l^infty
((b) holds: the row s meets only the blocks s-1,s,s+1).  Its diagonal kernels are om_s = V_s - V_{s-1} (mean value 0).
(A) with |nu|(B) instead of |nu(B)| the condition would hold (N=1, s large); (B) without the second inequality it would hold (1/(kN) ~ 2^{-s})."""
import numpy as np
from math import pi
def fej(M,t):
    s=np.sin(t/2); z=np.abs(s)<1e-14
    return np.where(z,float(M),(np.sin(M*t/2)/np.where(z,1,s))**2/M)
V=lambda s,t: 2*fej(2**(s+1),t)-fej(2**s,t)
om=lambda s,t: V(s,t)-V(s-1,t)
def integ(f,a,b,n):
    x,w=np.polynomial.legendre.leggauss(8); e=np.linspace(a,b,n+1); m=(e[1:]+e[:-1])/2; h=(e[1:]-e[:-1])/2
    return (f((m[:,None]+h[:,None]*x).ravel()).reshape(n,8)*w*h[:,None]).sum()
for k in (4,16,64):
    s=int(np.ceil(np.log2(64*k*k)))           # 2^{-s} << 1/k^2
    n=2**(s+2)
    a=2*integ(lambda t: np.abs(om(s,t)),0,1/k,n)/(2*pi); b=2*integ(lambda t: om(s,t),0,1/k,n)/(2*pi); c=2*integ(lambda t: np.abs(om(s,t)),1/k,pi,n)/(2*pi)
    # (B): window of radius r=2^{-s}
    r=2.0**-s; d=2*integ(lambda t: om(s,t),0,r,200)/(2*pi); e=2*integ(lambda t: np.abs(om(s,t)),r,min(pi,k*k*r),n)/(2*pi)
    print("k=%d s=%d: |om|(B(1,1/k))=%.4f, |om(B(1,1/k))|=%.5f, |om| outside=%.5f || r=2^-s: om(B(1,r))=%.4f, |om|(B(1,k^2 r)\\B(1,r))=%.4f"%(k,s,a,abs(b),c,d,e))
