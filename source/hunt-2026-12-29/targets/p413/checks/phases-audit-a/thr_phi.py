# second threshold in (25.1): total band width near E=f(0) as function of eta=phi-1/2 (lambda=20,u=50): 
import numpy as np, scipy.linalg as sl
from prop8_bands import Hbloch, F
def tot(p,q,lam,f,W,th1,phi,u,a,b):
    # because phi!=1/2 the Bloch bands are still obtained from kap=0,pi (nondegenerate, real symmetric up to gauge)
    e0=sl.eigvalsh(Hbloch(p,q,lam,f,W,th1,0.0,phi)); e1=sl.eigvalsh(Hbloch(p,q,lam,f,W,th1,np.pi,phi))
    lo=np.minimum(e0,e1); hi=np.maximum(e0,e1)
    s=(hi>u+a)&(lo<u+b)
    return np.sum(np.minimum(hi[s],u+b)-np.maximum(lo[s],u+a)), s.sum()
lam=20.;u=50.;f={0:u};W=3
print("lambda^-2=",lam**-2," heuristic critical eta=2/(pi*lam*u)=",2/(np.pi*lam*u))
for eta in [0,1e-4,3e-4,6e-4,1e-3,2.5e-3,5e-3]:
    print("eta=%.1e"%eta,' '.join('q=%d: %.2e(%d)'%((q,)+tot(p,q,lam,f,W,0.1234,0.5+eta,u,-1.,1.)) for (p,q) in F[5:11]))
