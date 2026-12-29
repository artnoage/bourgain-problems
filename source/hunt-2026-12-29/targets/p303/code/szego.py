import numpy as np
from dens import rho
Q=np.array([[1,0,0],[0,1/np.sqrt(2),1/np.sqrt(2)],[0,1/np.sqrt(2),-1/np.sqrt(2)]])
# Gauss-Legendre in omega on (0,pi/3) with endpoint clustering
x,w=np.polynomial.legendre.leggauss(60); u=(x+1)/2; w=w/2
om=np.pi/3*(u*u*(3-2*u)); jac=6*u*(1-u)
lo=le=0;diag=0;mean=0
for o,ww,j in zip(om,w,jac):
    r=Q@rho(np.tan(1.5*o))@Q.T
    lo+=ww*j*np.log(r[2,2].real); le+=ww*j*np.log(np.linalg.det(r[:2,:2]).real); mean+=ww*j*r.real
print('odd: 1-p>=',np.exp(lo),' even: tr(1-R_e)>=',2*np.exp(le/2),'total p <=',3-np.exp(lo)-2*np.exp(le/2))
print(mean.round(4))
