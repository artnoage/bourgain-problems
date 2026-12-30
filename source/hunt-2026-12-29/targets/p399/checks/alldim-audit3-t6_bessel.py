# Edge test D: u=J_k(2 pi rS |x|)e^{ik theta}, rS=.999 rho (circle of radius just below rho through xi_0: not removed at scale rho).
# columns: t; log(outer/inner)/(nu1^1.5 r rho); -log(outer)/(nu1^1.5 r rho). Allowed by (2.3): amplification exponent C_31 of order nu1 (not nu1^1.5).
import numpy as np
from scipy.special import jv
for rho in (2000,8000,32000):
    for nu in (1/64,1/512):
        c27=1/4; d=c27**2*nu; Ro=1+d/2; Ri=1+d/4; rS=.999*rho; x=2*np.pi*rS*Ro; row=[]
        for t in [0,1,2,4,8,16]:
            k=int(x*(1+t*d)); o=np.log(abs(jv(k,x))*np.sqrt(k)**(2/3)); i=np.log(abs(jv(k,2*np.pi*rS*Ri))*np.sqrt(k)**(2/3))
            row.append((t,round((o-i)/(nu**1.5*rho),3),round(-o/(nu**1.5*rho),3)))
        print("rho=%d nu1=1/%d"%(rho,round(1/nu)),row)
