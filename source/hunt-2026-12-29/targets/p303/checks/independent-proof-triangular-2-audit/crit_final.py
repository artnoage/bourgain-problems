"""Final statistics for the attack on Prop. 4.3: 64000 Haar coins; coins where the coarse grid gives an unexpected number of zeros are redone
with 400000 grid points.  Distances of critical angles are given in theta (mod 2pi/3); Omega=sigma+delta, theta=(-2 Omega-phi)/3."""
import numpy as np
from multiprocessing import Pool
from crit import *
def job(seed):
    rng=np.random.default_rng(1000+seed); o=[]
    for it in range(4000):
        C=haar(rng); x,y=coords(C); P=Phi(x,y); want=8 if P>1 else 12; Z=crit(C,2500); Z=Z[~np.isnan(Z[:,0])]; fine=0
        if len(Z)!=want: Z=crit(C,400000); Z=Z[~np.isnan(Z[:,0])]; fine=1
        om=np.sort(Z[:,7]); gap=2/3*np.diff(np.append(om,om[0]+2*np.pi)).min()
        dx=min(abs(x[0]-x[1]),abs(x[1]-x[2]),abs(x[0]-x[2])); dy=min(abs(y[0]-y[1]),abs(y[1]-y[2]),abs(y[0]-y[2]))
        o.append((P-1,dx,dy,len(Z)==want,fine,gap,abs(Z[:,6]).min(),abs(Z[:,4]-Z[:,0]).min()))
    return o
if __name__=="__main__":
    with Pool(8) as p: R=np.array(sum(p.map(job,range(16)),[]),float)
    print("coins",len(R)," redone with the fine grid",int(R[:,4].sum())," with the expected number of zeros",int(R[:,3].sum()))
    f=np.minimum(np.minimum(abs(R[:,0])**1.5,R[:,1]**2),R[:,2]**2); d=np.minimum(np.minimum(abs(R[:,0]),R[:,1]),R[:,2])
    print("min of (distance of critical angles in theta)/min(|Phi-1|^1.5,dx^2,dy^2): %.3f"%(R[:,5]/f).min())
    for a,b in ((0,.001),(.001,.01),(.01,.03),(.03,.06),(.06,1)):
        m=(d>=a)&(d<b); print("wall distance in [%g,%g): n=%d min|e2|=%.3e min|g-kappa|=%.3e min distance of critical angles=%.3e"%(a,b,m.sum(),R[m,6].min(),R[m,7].min(),R[m,5].min()))
