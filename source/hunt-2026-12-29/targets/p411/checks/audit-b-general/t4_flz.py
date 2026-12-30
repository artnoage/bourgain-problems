"""a(E) of (11.5) for v=(2 lam cos+2 mu sin)/(1-b cos) against sigma_E=arg W_E/(2 pi) of Fan-Li-Zhou (App.), and ell(E) against Cai-Yu's L(E)."""
from qp import *
b,lam,mu=0.5,0.3,2.0
v=lambda z: (2*lam*np.cos(TWOPI*z)+2*mu*np.sin(TWOPI*z))/(1-b*np.cos(TWOPI*z))
om=GOLD
print('strip half width',np.arccosh(1/b)/TWOPI)
def W(e,y,K=2048,nit=400): return Wfun(v,om,e,y,K,nit)
d=[]
for e in np.linspace(-6,6,13):
    aE=lam+b/2*e+1j*mu; s=np.sqrt(aE**2-b**2+0j)
    if s.imag<0: s=-s
    WE=aE+s
    r1=W(e,0.08); r2=W(e,0.14)
    d.append((e,r1[0].imag/TWOPI-np.angle(WE)/TWOPI,r1[0].real-np.log(abs(WE)/(1+np.sqrt(1-b*b))),abs(r1[0]-r2[0]),r1[1]))
for q in d: print('E=%5.2f  a(E)-argW_E/2pi=%+.12f  ell(E)-log(|W_E|/(1+sqrt(1-b^2)))=%+.2e  |W(y=.08)-W(y=.14)|=%.1e wind=%.3f'%q)
