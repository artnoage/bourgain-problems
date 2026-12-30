# sanity check of Theorem 1(iii) on a short chain (double precision, not a proof)
import numpy as np, numba as nb, time
@nb.njit(fastmath=False)
def force(z,v,eps,out):
    n=len(z)
    for j in range(n):
        zj=z[j]; f=abs(zj)**2*zj
        if j+1<n:
            w=z[j+1]; f+=zj*2*(zj*np.conj(w)).real+(abs(zj)**2+abs(w)**2)*w
            if j+2<n: f+=0.5*w*w*np.conj(z[j+2])
        if j-1>=0:
            w=z[j-1]; f+=zj*2*(zj*np.conj(w)).real+(abs(zj)**2+abs(w)**2)*w
            if j-2>=0: f+=0.5*w*w*np.conj(z[j-2])
        if j-1>=0 and j+1<n: f+=np.conj(zj)*z[j-1]*z[j+1]
        out[j]=-1j*eps*f
@nb.njit(parallel=True)
def run(Z,V,eps,dt,nt):
    m,n=Z.shape; res=np.zeros((m,n))
    for a in nb.prange(m):
        z=Z[a].copy(); v=V[a]; I=np.abs(z)**2
        k1=np.zeros(n,np.complex128);k2=k1.copy();k3=k1.copy();k4=k1.copy()
        h=np.exp(-1j*v*dt/2)
        for t in range(nt):    # integrating factor RK4
            force(z,v,eps,k1); zh=h*z
            force(h*(z+0.5*dt*k1),v,eps,k2)
            force(zh+0.5*dt*k2,v,eps,k3)
            force(h*(zh+dt*k3),v,eps,k4)
            z=h*(zh+dt/6*(h*k1+2*k2+2*k3))+dt/6*k4
            for j in range(n):
                r=abs(abs(z[j])**2/I[j]-1)
                if r>res[a,j]: res[a,j]=r
    return res
rng=np.random.default_rng(2)
nn=8; j=np.arange(-nn,nn+1); w=np.maximum(1,abs(j)).astype(float)
m=256
for kind in ('det','gauss'):
  for M in (3.0,):
    V=rng.random((m,2*nn+1)); X=np.ones((m,2*nn+1),complex) if kind=='det' else (rng.normal(size=(m,2*nn+1))+1j*rng.normal(size=(m,2*nn+1)))/np.sqrt(2)
    Z=(w**(-M/2)*X).astype(np.complex128)
    for eps in (0.03,0.01,0.003,0.001):
        T=min(2/(eps*nn**-M),4e5); dt=0.2; t0=time.time(); r=run(Z,V,eps,dt,int(T/dt)); s=r.max(axis=1)
        print(kind,"M",M,"eps",eps,"T %.2g"%T,"quantiles of sup_j,t | |z|^2/I-1 | (10,50,90%%): %.3g %.3g %.3g"%tuple(np.quantile(s,[.1,.5,.9])),"P(sup>1/3)=%.3f"%(s>1/3).mean()," eps^{2/5}=%.3f"%eps**0.4," %.0fs"%(time.time()-t0),flush=True)
