import numpy as np
from strip_lyap import expo
w=(np.sqrt(5)-1)/2; lam=20.0
for u in [3.0,-5.0,8.0,60.0]:
    for sgn in [1,-1]:
        for dE in [1e-6,1e-5,1e-4,1e-3]:
            print('u=%g dE=%g'%(u,sgn*dE),' '.join('K=%d,L=%d: %.6f'%(K,L,expo(lam,u,0.5,u+sgn*dE,K,L,w,0.1234)) for (K,L) in [(1,120000),(2,120000),(3,120000)]),flush=True)
