# N2: Section 3 checks: N(E(x+aw)) = 1-2||x+aw||, location of eigenfunctions, slopes (Lemma 3.3), (3.9)
import numpy as np
from scipy.linalg import eigh_tridiagonal
from n1_dos import sym_spec
rng=np.random.default_rng(5)
w=(np.sqrt(5)-1)/2; tau=1.01
dist=lambda y: abs(y-np.round(y))
def kappa(x,K=400):
    k=np.arange(-K,K+1); return (dist(2*x-k*w)*(1+abs(k))**tau).min()
for lam in (8,20,100):
    ev=sym_spec(lam,w,40000); NN=len(ev)
    Nf=lambda E: np.searchsorted(ev,E,side='right')/NN
    worst=0; loc=0; rat=[]; bad=0; res=[]
    for trial in range(300):
        x=rng.random()
        if trial%3==1: # close to a resonance 2x = k w
            k=rng.integers(-6,7); x=(k*w)/2+rng.choice([0,0.5])+10**(-rng.uniform(1,5))*rng.choice([-1,1])
        L=150; n=np.arange(-L,L+1)
        d=np.cos(2*np.pi*(x+n*w)); e=np.full(2*L,1/lam)
        E,V=eigh_tridiagonal(d,e)
        # candidate for a=0: eigenvalue with N(E)=1-2||x||
        target=1-2*dist(x)
        # among eigenfunctions with mass in |n|<=20 choose the closest in N
        c=[j for j in range(len(E)) if (V[abs(n)<=12,j]**2).sum()>0.5]
        j=min(c,key=lambda j:abs(Nf(E[j])-target))
        worst=max(worst,abs(Nf(E[j])-target))
        kap=kappa(x)
        sl=(V[:,j]**2*(-2*np.pi*np.sin(2*np.pi*(x+n*w)))).sum()
        # weighted sup: max |psi(n)| e^{5|n|}... only for lam>=e^5; use rate log(lam/2)
        rate=np.log(lam/2)
        m=np.log(np.maximum(abs(V[:,j]),1e-14))+rate*abs(n)
        sel=abs(V[:,j])>1e-12
        amp=np.exp(m[sel].max())
        res.append((kap,abs(sl),amp))
    r=np.array(res); 
    print('lam',lam,'max |N(E(x))-(1-2||x||)| =',worst,' (1/NN=%.1e)'%(1/NN))
    q=np.log(r[:,1])/np.log(np.minimum(r[:,0],0.5))
    print('   min slope/kappa =',(r[:,1]/r[:,0]).min(),'  max exponent log|E\'|/log kappa =',q.max())
    print('   max amp*kappa^2 =',(r[:,2]*r[:,0]**2).max(),' max amp*kappa =',(r[:,2]*r[:,0]).max(), ' min kappa',r[:,0].min())
