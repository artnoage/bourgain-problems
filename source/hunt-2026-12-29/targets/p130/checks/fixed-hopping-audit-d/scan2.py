import numpy as np, sys, time, pickle
from multiprocessing import Pool
from drv import *
kind=sys.argv[1]; nreal=int(sys.argv[2]); W=float(sys.argv[3]); N=int(sys.argv[4]); out=sys.argv[5]; Tmax=float(sys.argv[6]) if len(sys.argv)>6 else 1e6
n=2*N+1; X=np.arange(-N,N+1); A=np.array([float(v) for v in sys.argv[7].split(",")]) if len(sys.argv)>7 else np.array([1,.3,.1,.03,.01,1e-3,1e-4,1e-5])
if kind.startswith('exp'): prof=np.exp(-float(kind[3:])*np.abs(X))
elif kind.startswith('pol'): prof=np.maximum(1,np.abs(X)).astype(float)**(-float(kind[3:]))
def one(seed):
    rng=np.random.default_rng(1000+seed); V=rng.uniform(0,W,n)
    z=np.sqrt(rng.uniform(0,1,n))*np.exp(2j*np.pi*rng.uniform(0,1,n)); u0=np.sqrt(prof)*z
    q=np.repeat(u0[:,None],8,1); b=np.ones(n); dt=0.25; ev=40; T0=0; res=[]
    E,psi,B,m=setup(V,dt); lab=label(psi)
    J0=np.abs(psi@u0)**2
    Bm=2*(psi**2)@((psi**2).T); Bm[np.diag_indices(n)]/=2     # B_ij=(2-delta) sum psi_i^2 psi_j^2
    Jmax=np.repeat(J0[:,None],8,1); Jmin=Jmax.copy(); Q=np.repeat((np.abs(u0)**2)[:,None],8,1); Wm=np.full((n,8),np.inf); ph=np.zeros((n,8))
    for T1 in (1e3,1e4,1e5,1e6,1e7):
        if T1>Tmax*1.001: break
        R=run(V,b,A,q,dt,T1-T0,ev,r=10); q=np.array(R['qT'])
        Jmax=np.maximum(Jmax,R['Jmax']); Jmin=np.minimum(Jmin,R['Jmin']); Q=np.maximum(Q,R['Qmax']); Wm=np.minimum(Wm,R['Wmin']); ph=ph+R['dphi']; T0=T1
        res.append(dict(T=T1,Jmax=Jmax[lab].copy(),Jmin=Jmin[lab].copy(),Q=Q.copy(),W=Wm.copy(),om=(-ph/T1)[lab].copy()))
    return dict(seed=seed,V=V,u0=u0,E=E[lab],psi=psi[lab],J0=J0[lab],B1=(Bm@J0)[lab],res=res)
if __name__=='__main__':
    t=time.time()
    with Pool(8) as P: R=P.map(one,range(nreal),chunksize=1)
    pickle.dump(dict(kind=kind,W=W,N=N,A=A,prof=prof,R=R),open(out,'wb')); print('done',time.time()-t)
