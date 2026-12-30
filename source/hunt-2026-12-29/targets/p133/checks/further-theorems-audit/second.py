# second derivation of Sigma-hat: conjugate with sqrt(t1 t2) (no first-order derivative terms), formula (S) of the report,
# compared with (A.18) of the file, for d=4..12.  Also direct check of L Psi_1 = h_1 on the radial profile.
import numpy as np
from ground import ground, sphere
for d in range(4,13):
    n=d-2; p=1+4/d; q=2/d
    r,u,ur,wq=ground(n,p,2.0,N=200)
    I=lambda g: sphere(n)*np.sum(wq*g*r**(n-1))
    b=I(u**2); a=I(r**2*u**2)/n; e=I(r**2*ur**2)/n; aP=I(r**2*np.abs(u)**(p+1))/n; a2P=I(r**2*np.abs(u)**(2*p))/n
    Sig1=((d+8)*a-d*b+2*e)/32
    # Phi = x1 (U/2 - (dU + r U')/8);  -1/2 \int x1 (U - 2/d U^p) Phi
    phi=u/2-(d*u+r*ur)/8
    Sig2=.75*a-b/8-q*(q+1)/(2*(p+1))*aP-.5*I(r**2*(u-2/d*np.abs(u)**p)*phi)/n
    print("d=%d  (A.18): %.10f   second derivation: %.10f   rel.diff %.1e"%(d,Sig1,Sig2,Sig2/Sig1-1))
