"""Test of (11.5),(11.6): zeros zeta(e) of the Dirichlet determinant on [-60,60] vs theta_+(e), theta_-(e)."""
from qp import *
lam=1.7
v=Pot({1:lam,2:lam*(0.10-0.12j),3:lam*0.03j})   # 2lam cos + 2nd and 3rd harmonics, not even
om=GOLD
# window of heights with slope 2 pi ?
def Ly(e,y,K=4096,nit=400):
    x=np.arange(K)/K; z=x+1j*y
    t=tau_iter(v,om,e,z,nit); g=e-v(z)-t
    return np.mean(np.log(np.abs(g)))
e=0.3+0.05j
ys=np.linspace(0.02,0.34,17)
L=[Ly(e,y) for y in ys]
print('slopes/2pi:',np.round(np.diff(L)/np.diff(ys)/TWOPI,4))
