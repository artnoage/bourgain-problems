# Distribution of sgn(c_w) w mod q over G_q = SL_2(Z/qZ), for w in F\{e} with |c_w| <= T.
# The sign makes the matrix a function of +-w, so this tests the even and the odd components of l^2(G_q) together:
# every class should be hit equally often, and the relative deviation should decrease like a power of T.
import numpy as np
from ps import *
from count import words
key=lambda M,q: ((M[...,0]*q+M[...,1])*q+M[...,2])*q+M[...,3]
Ts=[1e4,1e5,1e6,1e7,1e8,1e9,3e9]
a,b,c,d,_=words(Ts[-1])
print("words with |c_w| <= %.0e: %d"%(Ts[-1],len(c)))
for q in [5,7,11]:
    nG=sum((A*D-B*C)%q==1 for A in range(q) for B in range(q) for C in range(q) for D in range(q))
    for T in Ts:
        m=np.abs(c)<=T; s=np.sign(c[m])
        cnt=np.unique(key(np.stack([s*a[m],s*b[m],s*c[m],s*d[m]],1)%q,q),return_counts=True)[1]
        full=np.zeros(nG); full[:len(cnt)]=cnt; dev=full/full.mean()-1
        print("q=%d T=%.0e words=%d classes hit %d of %d  rms rel. deviation %.4f (random sampling would give %.4f)  max %.3f"
              %(q,T,m.sum(),len(cnt),nG,np.sqrt(np.mean(dev**2)),1/np.sqrt(full.mean()),np.max(np.abs(dev))))
