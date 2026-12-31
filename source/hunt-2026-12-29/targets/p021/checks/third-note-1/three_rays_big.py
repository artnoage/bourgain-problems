# continuation of three_rays.py to larger degree: upsample the best solutions of degree n to degree 2n and re-optimise
import numpy as np
from three_rays import *
def opt(arg):
    fun,n,x,it=arg; L=16*n; d=2 if fun=='three' else 1; f=three if fun=='three' else two
    for eps in (1e-1,1e-2,1e-3):
        r=minimize(f,x,args=(n,L,eps),jac=True,method='L-BFGS-B',options=dict(maxiter=it,maxcor=30)); x=r.x
        A=(x[:d*n]+1j*x[d*n:]).reshape(d,n); x=x/np.sqrt((abs(field(A,L))**2).sum(0)).mean()
    return f(x,n,L,1e-9)[0],x
def start(fun,n,seed):
    rng=np.random.default_rng(seed); d=2 if fun=='three' else 1
    m=rng.integers(2,9); pts=np.exp(2j*np.pi*(rng.random()+rng.random(m)*10**(-rng.uniform(0,2)))); rho=1-1/n**rng.uniform(0.5,1)
    ks=np.arange(1,n+1); mass=(rng.normal(size=(d,m))+1j*rng.normal(size=(d,m)))
    a=np.array([sum(mass[j,i]*(rho*np.conj(pts[i]))**ks for i in range(m)) for j in range(d)])
    a=a/np.sqrt((abs(field(a,16*n))**2).sum(0)).mean()
    return np.concatenate([a.real.ravel(),a.imag.ravel()])
def up(x,n,d,kind):
    a=(x[:d*n]+1j*x[d*n:]).reshape(d,n); b=np.zeros((d,2*n),complex)
    if kind==0: b[:,:n]=a
    else:       # g(z^2)-type and pushed towards the circle: extrapolate the coefficients
        k=np.arange(1,2*n+1); 
        for j in range(d): b[j]=np.interp(k/2,np.arange(1,n+1),a[j].real)+1j*np.interp(k/2,np.arange(1,n+1),a[j].imag)
    return np.concatenate([b.real.ravel(),b.imag.ravel()])
if __name__=="__main__":
    with Pool(8) as p:
        pool={}
        for fun,d in (('three',2),('two',1)):
            res=p.map(opt,[(fun,64,start(fun,64,s),1500) for s in range(96)]); res.sort(key=lambda t:t[0]); n=64
            print(fun,n,"best",round(res[0][0],4),flush=True)
            while n<2048:
                cand=[(fun,2*n,up(x,n,d,k),1500) for (v,x) in res[:8] for k in (0,1)]+[(fun,2*n,start(fun,2*n,1000+s),1500) for s in range(16)]
                res=p.map(opt,cand,chunksize=1); res.sort(key=lambda t:t[0]); n*=2
                print(fun,n,"best",[round(r[0],4) for r in res[:4]],"1/log n = %.4f"%(1/np.log(n)),flush=True)
