# F fixed (= F_{0.05} of the example), eps -> 0: largest change of the actions up to the time (pi/6)/eps over random data and data on the curve
import numpy as np
from example import Ex,e,phi0,ell,rk4,nu
rng=np.random.default_rng(3)
E=Ex(0.05)
n=1500
t=rng.uniform(-0.5,E.S+0.5,n); y=0.05*rng.uniform(-1,1,n)
J=e(phi0+0.05*t)+0.05*rng.uniform(-1,1,(n,2)); P=E.thstar(t)+y[:,None]*nu(phi0+0.05*t)
P[0]=0.; J[0]=e(np.array(phi0))
for eps in (0.05,0.025,0.0125,0.00625):
    th,I,mx=rk4(E,P.copy(),J.copy(),eps,ell/eps,0.02)
    print(eps,'start on the curve: %.3f'%mx[0],'max over data %.3f'%mx.max(),'median %.4f'%np.median(mx),flush=True)
