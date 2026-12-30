# N1: density of states of h = (1/lam)(shift+shift^*) + cos 2pi(x+n w) at large lam; test of Prop 4.1
import numpy as np
from scipy.linalg import eigh_tridiagonal
rng=np.random.default_rng(1)
def spec(lam,w,n,x):
    d=np.cos(2*np.pi*(x+np.arange(n)*w)); e=np.full(n-1,1/lam)
    return eigh_tridiagonal(d,e,eigvals_only=True)
def sym_spec(lam,w,n):
    # average over x and x+1/2 to have the exact symmetry N(-E)=1-N(E)
    a=spec(lam,w,n,0.1234); return np.sort(np.concatenate([a,-a]))
def pmax(ev,E,eps,mus,strict=None):
    n=len(ev)
    N=(np.arange(n)+0.5)/n
    y=E-ev
    # distance of y to the spectrum
    j=np.searchsorted(ev,y); jl=np.clip(j-1,0,n-1); jr=np.clip(j,0,n-1)
    dist=np.minimum(abs(ev[jl]-y),abs(ev[jr]-y))
    ok=dist<=eps
    u=N[ok]; v=j[ok]/n
    best=(0,None,None)
    for mu in mus:
        z=np.sort(v-mu*u)
        k=np.searchsorted(z,z+2*eps,side='right')-np.arange(len(z))
        if len(k)==0: continue
        i=k.argmax(); p=k[i]/n
        if strict is not None:
            beta=z[i]+eps
            if max(abs(E),abs(1+mu),abs(1-beta))<strict: continue
        if p>best[0]: best=(p,mu,z[i]+eps)
    return best,ok.mean()
if __name__=="__main__":
    n=20000
    gold=(np.sqrt(5)-1)/2
    for w,name in ((gold,'golden'),(np.sqrt(2)-1,'silver')):
        for lam in (6,20,100):
            ev=sym_spec(lam,w,n)
            # Hoelder constant of N
            N=(np.arange(len(ev))+0.5)/len(ev)
            H=0
            for k in (1,3,10,30,100,300,1000,3000,10000):
                dE=ev[k:]-ev[:-k]; H=max(H,((k/len(ev))/np.maximum(dE,1e-9)**0.4).max() if k>=30 else 0)
            print(name,'lam',lam,'max|N-N\'|/|E-E\'|^0.4 =',round(H,3))
            for eps in (1e-2,3e-3,1e-3):
                mus=np.arange(-1,1+1e-9,2*eps)
                out=[]
                for E in (0.0,0.01,0.03,0.1,0.3,0.7,1.0,1.5):
                    b,m=pmax(ev,E,eps,mus,strict=0.02 if E<0.02 else None)
                    out.append((E,round(b[0],4),None if b[1] is None else round(b[1],3),None if b[2] is None else round(b[2],3)))
                print('  eps',eps,' (E,pmax,mu,beta):',out)
