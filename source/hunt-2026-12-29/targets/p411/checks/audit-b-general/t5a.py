from fl2 import *
import time
t=time.time(); v=Pot({1:1.7}); m=M2(v,GOLD,0.15,n=1000000,ns=2000); print('init',time.time()-t)
# checks: Lyapunov exponent = log lam on spectrum, N accuracy versus labels in gaps
print('L-log lam on the sample: median %.2e max %.2e'%(np.median(abs(m.Lx-np.log(1.7))),np.max(abs(m.Lx-np.log(1.7)))))
t=time.time(); r=flat2(m,m,0.0,[1e-2,1e-3,1e-4]); print('E=0',r,time.time()-t)
t=time.time(); r=flat2(m,m,0.15,[1e-2,1e-3,1e-4]); print('E=.15',r,time.time()-t)
