# test (not a proof): two-particle operator on the strip |n1-n2|<=2, 300 sites, eta=0, f=u*lam*delta_0
import numpy as np, scipy.linalg as la
from kc_fun import top_K, top_H
def run(ka,om,lam,th,L=300,W=2):
    s2=np.sin(np.pi*om)**2; u=(ka*s2)**.5
    S=[(n,n+j) for n in range(L) for j in range(-W,W+1)]; ix={s:i for i,s in enumerate(S)}
    H=np.zeros((len(S),)*2)
    for (a,b),i in ix.items():
        H[i,i]=lam*(np.cos(2*np.pi*(th+a*om))+np.cos(2*np.pi*(th+.5+b*om)))+(u*lam if a==b else 0)
        for t in ((a+1,b),(a,b+1)):
            j=ix.get(t)
            if j is not None: H[i,j]=H[j,i]=1
    e=la.eigvalsh(H); s=lam*(e-u*lam); s=s[abs(s)<(u-2)*lam*lam/2]
    r=2*u/s2
    return abs(s).max()/r, s.min()/r, top_K(ka,om), len(s)
for om in (0.47421,(5**.5-1)/2):
    kc=4+top_H(1,om)
    for ka in (kc-.35,kc+.35):
        for lam in (100,1000):
            a,mn,b,n=run(ka,om,lam,0.1234)
            print('om=%.5f kc=%.4f ka=%.4f u=%.4f lam=%d: max|E-f(0)|/r = %.4f, min s/(lam r)=%.4f, |mu(s+)| = %.4f, eigenvalues near f(0): %d'%(om,kc,ka,(ka*np.sin(np.pi*om)**2)**.5,lam,a,mn,b,n))
