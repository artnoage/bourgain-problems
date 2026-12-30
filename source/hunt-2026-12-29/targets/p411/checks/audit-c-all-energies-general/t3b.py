import numpy as np
from t2_a import V, m_fun, slope
from t3_gk import gk
om=(np.sqrt(5)-1)/2; lam=1.5
for y in (0.12,0.18):
  for kap in (0.03,0.01,0.003,0.001):
    b={2:kap,3:-0.6*kap,4:0.3*kap}
    c={1:2*lam,2:0.7*kap,3:-0.2*kap}; s={k:-2*bk for k,bk in b.items()}
    res=[]
    for e in (-0.8,0.1,0.9):
        h=1e-3
        x,m=m_fun(c,s,e,y,n=1500); mp=(m_fun(c,s,e+h,y,n=1500)[1]-m_fun(c,s,e-h,y,n=1500)[1])/(2*h)
        lhs=np.mean(mp/m).imag
        gp=(gk(lam,e+h,om,0.45)-gk(lam,e-h,om,0.45))/(2*h)
        rhs=sum(bk*gp[k].real for k,bk in b.items())
        res.append((lhs,rhs))
    print('y',y,'kappa',kap,'slope',round(slope(c,s,0.1,y),5),' '.join(f'lhs {l:.6e} rhs {r:.6e} diff/kap^2 {(l-r)/kap**2:.3f};' for l,r in res))
