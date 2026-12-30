import numpy as np, sys
from gen import *
lam,om,h,dy,K=2.0,float(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4])
level=np.log(lam)+2*np.pi*h; idx=np.arange(0,K,2)
def smin(d,e,ret=False):
    M=Tmat({1:lam,3:d},om,h+dy,h,e,K,1024,40)[:,idx]; A=np.concatenate([M.real,M.imag])/np.sqrt(len(e))*lam
    U,S,Vt=np.linalg.svd(A,full_matrices=False); return (S[-1],S[-2],Vt[-1])
ds=[float(t) for t in sys.argv[5:]]
e=curve({1:lam,3:ds[len(ds)//2]},om,level,2*K,int(40/level)+30)
from scipy.optimize import minimize_scalar
v=[smin(d,e) for d in ds]
for d,s in zip(ds,v): print(f'd={d:.6f} smin={s[0]:.3e} next={s[1]:.2e}')
i=int(np.argmin([s[0] for s in v])); a=ds[max(i-1,0)]; b=ds[min(i+1,len(ds)-1)]
r=minimize_scalar(lambda d: smin(d,e)[0],bounds=(a,b),method='bounded',options=dict(xatol=1e-13)); s=smin(r.x,e)
print(f'minimum at d={r.x:.12f}: smin={s[0]:.3e}, next={s[1]:.2e}, kernel u_k (k=1,3,..) {np.array2string(s[2][:10],precision=3)}')
