import numpy as np
from crit import *
rng=np.random.default_rng(6)
n=0
while True:
    C=haar(rng); x,y=coords(C)
    if Phi(x,y)>1: continue
    n+=1
    Z=crit(C); Z=Z[~np.isnan(Z[:,0])]; rho,gam,phi,delta=data(C)
    ths=np.sort(np.unique(np.round(np.mod((-2*Z[:,7]-phi)/3,2*np.pi/3),9))); gaps=np.diff(np.append(ths,ths[0]+2*np.pi/3))
    if gaps.min()>.16 and abs(Z[:,6]).min()>.1 and abs(Z[:,4]-Z[:,0]).min()>.25: break
print("coins with Phi<1 drawn:",n,"Phi=",Phi(x,y),"x=",np.round(x,4),"y=",np.round(y,4))
for grid in (6000,60000,400000):
    Z=crit(C,grid); Z=Z[~np.isnan(Z[:,0])]; o=np.argsort(np.mod((-2*Z[:,7]-phi)/3,2*np.pi/3)); Z=Z[o]
    print("grid",grid,"solutions (each critical zero counted twice):",len(Z))
    for z in Z[::2]: print("   theta mod 2pi/3 = %.7f  kappa=%+.5f g=%+.5f g-kappa=%+.5f e2=%+.5f"%(np.mod((-2*z[7]-phi)/3,2*np.pi/3),z[0],z[4],z[4]-z[0],z[6]))
