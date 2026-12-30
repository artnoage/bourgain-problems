# Lemma 3.3: N(E(x)) = 1 - 2||x||  ; and L = log(lam) on the spectrum ; and w = L + i pi (1-N)
import numpy as np
from scipy.linalg import eigh_tridiagonal, eigvalsh_tridiagonal
om=(np.sqrt(5)-1)/2
def nint(x): return np.abs(x-np.round(x))
for lam in (1.3,1.5,2.5):
    # IDS from a large box, average over a few phases
    K=6000
    ev=np.sort(np.concatenate([eigvalsh_tridiagonal(2*lam*np.cos(2*np.pi*(th+om*np.arange(K))),np.ones(K-1)) for th in (0.1234,0.377,0.7771)]))
    N=lambda e: np.searchsorted(ev,e,side='right')/len(ev)
    rng=np.random.default_rng(1)
    worst=0; cnt=0
    dif=[]
    for x in rng.uniform(0,1,12):
        n=np.arange(-300,301)
        w,V=eigh_tridiagonal(2*lam*np.cos(2*np.pi*(x+om*n)),np.ones(600))
        # eigenfunctions localized near 0
        for j in range(len(w)):
            c=np.argmax(np.abs(V[:,j])); 
            if abs(n[c])<=3:
                # find a with N(E)=1-2||x+a om||
                a=np.arange(-40,41)
                d=np.abs(N(w[j])-(1-2*nint(x+a*om)))
                k=np.argmin(d)
                dif.append((d[k],a[k]-n[c]))
    dif=np.array(dif)
    print("lam",lam,"#",len(dif),"max |N(E)-(1-2||x+a om||)| best a:",dif[:,0].max(),"median",np.median(dif[:,0])," |a-centre| max",np.abs(dif[:,1]).max())
    # Lyapunov exponent on spectrum via Thouless
    e0=ev[len(ev)//3]
