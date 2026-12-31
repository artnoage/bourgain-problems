"""Are the residuals ~1e-3 of the fit of (3.1) at some extrema (coins seed 6, 7 of endtoend.py) quadrature errors?  Same fit with finer grids / other s0."""
import numpy as np, sys
from multiprocessing import Pool
from crit import *
from complexC import CC
from endtoend import Mplus, basis
def pick(seed,want,gmin,emin,vmin):
    rng=np.random.default_rng(seed)
    while True:
        C=haar(rng); x,y=coords(C)
        if (Phi(x,y)>1)!=want: continue
        Z=crit(C); Z=Z[~np.isnan(Z[:,0])]; rho,gam,phi,delta=data(C)
        ths=np.sort(np.unique(np.round(np.mod((-2*Z[:,7]-phi)/3,2*np.pi/3),9))); gaps=np.diff(np.append(ths,ths[0]+2*np.pi/3))
        if len(Z)!=(8 if want else 12): continue
        if gaps.min()>gmin and abs(Z[:,6]).min()>emin and abs(Z[:,4]-Z[:,0]).min()>vmin: return C,Z,ths,phi,gam
if __name__=="__main__":
    t0=.04; Kd=4; fit=t0*np.array([.24,.32,.42,.54,.68,.84,1.]); chk=t0*np.array([.27,.48,.76]); T=np.concatenate([fit,-fit,chk,-chk])
    for seed,idx in ((7,0),(7,2),(6,3),(6,5)):
        C,Z,ths,phi,gam=pick(seed,False,.1,.05,.12); co=CC(C,np.zeros((3,3)),phi)
        z=min(Z,key=lambda z:abs((np.mod((-2*z[7]-phi)/3,2*np.pi/3)-ths[idx]+1)%(2*np.pi/3)-1)); th0=(-2*z[7]-phi)/3
        bs=(np.angle(z[0]+1j*z[1:4])-gam+(th0+phi)/2)[1:]; print("seed",seed,"critical angle no.",idx+1,"e2=%.3f g-kappa=%.3f"%(z[6],z[4]-z[0]),flush=True)
        for N,s0 in ((1300,.15),(1300,.3),(1300,.5),(2200,.5)):
            jobs=[(C,phi,th0,bs,co.bc(th0+t,bs)-bs,th0+t,N,s0) for t in T]
            with Pool(8 if N<2000 else 3) as p: Ms=p.map(Mplus,jobs,chunksize=1)
            Y=np.array([M.ravel() for M in Ms]); n=len(fit)*2; X=np.array([basis(t,Kd) for t in T]); sol=np.linalg.lstsq(X[:n],Y[:n],rcond=None)[0]
            B0=sol[Kd+1].reshape(3,3); s=np.linalg.svd(B0)[1]
            print("   N=%d s0=%.2f: residual at fit points %.1e, at other points %.1e, sv2/sv1 of B0 %.1e, |B0|=%.4f"%(N,s0,abs(X[:n]@sol-Y[:n]).max(),abs(X[n:]@sol-Y[n:]).max(),s[1]/s[0],s[0]),flush=True)
