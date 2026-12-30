# Q(xi)=a sum xi_i^2 - a^2 (sum xi_i)^2 : with one coordinate removed (r-1 coordinates) positive definite iff (r-1)a<1.
# (r-1)a<1 with a=p/(2r): r=1: always, r=2: p<4, r=3: p<3.  And special exponent a'<1/2 for r=3 in Section 6.
import numpy as np
for r in (1,2,3,4):
    for p in (2.5,2.9,3.1,3.5,3.9,3.99):
        a=p/2/r
        if r==1: lam=a
        else:
            M=a*np.eye(r-1)-a*a*np.ones((r-1,r-1)); lam=np.linalg.eigvalsh(M).min()
        full=np.linalg.eigvalsh(a*np.eye(r)-a*a*np.ones((r,r))).min()
        print("r=%d p=%.2f (r-1)a=%.3f  min eig on {xi_i0=0}: %.4f   full Q: %.4f"%(r,p,(r-1)*a,lam,full))
