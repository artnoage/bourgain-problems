# Typical-frequency condition for fixed phi, odd v with extra critical points; and phi=1/2, type II (sin).
# Observed: at t* = -(phi+p*om)/2 the smallest slope |g_i| and the smallest gap between energies of distant localized modes.
import os
os.environ["OMP_NUM_THREADS"]="1"
import numpy as np
from scipy.linalg import eigh_tridiagonal
from multiprocessing import Pool
def make(a2,a3):
    xs=np.linspace(0,1,20001); f=lambda x: np.sin(2*np.pi*x)+a2*np.sin(4*np.pi*x)+a3*np.sin(6*np.pi*x)
    A=np.max(np.abs(f(xs)))
    return (lambda x:f(x)/A),(lambda x:(2*np.pi*np.cos(2*np.pi*x)+4*np.pi*a2*np.cos(4*np.pi*x)+6*np.pi*a3*np.cos(6*np.pi*x))/A)
def stats(arg):
    a2,a3,lam,phi,om,M=arg
    v,dv=make(a2,a3); res=[]
    for (p,br) in [(0,0.),(0,.5),(1,0.),(1,.5)]:
        t=-(phi+p*om)/2+br
        lo=(p//2)-M; n=np.arange(lo,p-lo+1)
        e,psi=eigh_tridiagonal(v(t+n*om),np.full(len(n)-1,1/lam))
        g=(psi**2).T@dv(t+n*om); a=n[np.argmax(np.abs(psi),axis=0)]
        inn=np.abs(a-p/2)<=0.8*M
        de=np.abs(e[:,None]-e[None,:]); far=(np.abs(a[:,None]-a[None,:])>M**0.5)&inn[:,None]&inn[None,:]
        res.append((np.abs(g[inn]).min(), de[far].min()))
    r=np.array(res); return r[:,0].min(), r[:,1].min()
if __name__=="__main__":
    rng=np.random.default_rng(7)
    with Pool(8) as P:
        for (a2,a3,lam,phi,name) in [(0.8,0.0,30.,0.37,'generic phi'),(0.8,0.0,30.,-2*0.1477,'phi=-2x0: critical point of v at t* for p=0'),(0.0,0.0,30.,0.37,'sin'),(0.0,0.0,30.,0.5,'sin, phi=1/2 (excluded by (23.1))'),(0.0,0.0,30.,0.501,'sin, phi=.501'),(0.8,0.0,30.,0.5,'odd, not type II, phi=1/2')]:
            if 'critical' in name:
                v,dv=make(a2,a3); xs=np.linspace(0.05,0.45,400001); d=dv(xs); i=np.where(np.diff(np.sign(d))!=0)[0]; x0=xs[i[0]]; phi=-2*x0
            for M in (50,100,200):
                oms=rng.random(400)
                r=np.array(P.map(stats,[(a2,a3,lam,phi,o,M) for o in oms],chunksize=10))
                print(f"{name:48s} phi={phi:+.4f} M={M:4d}: quantiles (1%,5%,50%) of min|slope| {np.quantile(r[:,0],[.01,.05,.5])}; of min gap of distant modes {np.quantile(r[:,1],[.01,.05,.5])}",flush=True)
