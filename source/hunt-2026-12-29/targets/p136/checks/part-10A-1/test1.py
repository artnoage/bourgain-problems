import numpy as np
from gaps import *
rng=np.random.default_rng(5)
def fd_hess(I,x,q):
    N=len(I); H=np.zeros((N,N))
    for n in range(N):
        d=1e-4*max(I[n],1e-2) if I[n]>2e-2 else 1e-2*I[n]
        Ip=I.copy(); Im=I.copy(); Ip[n]+=d; Im[n]-=d
        cp=solve(Ip,q,x)[1]; cm=solve(Im,q,x)[1]
        H[:,n]=8*(cp.ek-cm.ek)/(2*d)
    return H
for I in ([0.3],[5.0],[0.3,0.2],[1.0,2.0],[0.5,1.5,0.7],[2,0.1,3.0],[1,1,1,1.0],list(rng.uniform(0.1,2,5)),[4,1e-3,2,1e-2,1.0]):
    I=np.array(I,float); q=48
    x,c,r=solve(I,q)
    M=c.second(); H=fd_hess(I,x,q)
    ev=np.linalg.eigvalsh(M)
    print("I =",np.round(I,4)," res %.1e"%r," l0=%.4f"%c.l0," gaps",np.round(c.gam,3))
    print("   rho =",c.rho," max|M+H|/max|H| = %.1e"%(np.abs(M+H).max()/np.abs(H).max())," asym(H) %.1e"%(np.abs(H-H.T).max()/np.abs(H).max())," eig(-D2H*) =",np.round(ev,5))
