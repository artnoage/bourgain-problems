"""(A1) for example A: first break point y_+(e) and second break point y_2(e) of L(e,.) for dist(e,Sigma)<=r, r slightly larger than the largest gap."""
import numpy as np
from scipy.linalg import eigvalsh_tridiagonal
from common import *
pot=POT_A
ev = eigvalsh_tridiagonal(pot.v(0.1234567 + OMEGA * np.arange(4181)), np.ones(4180))
gaps = np.diff(ev); keep = np.r_[True, gaps < 0.03] | np.r_[gaps < 0.03, True]
S = ev[keep]
r=1.95
print("largest gap", np.diff(S).max(), "Sigma hull", S[0], S[-1])
def L(e,y,nx=512,nit=50): return green_avg(pot,e,y,nx=nx,nit=nit)[1]
worst=[0,9]; bad=0; n=0
ys=np.array([0.245,0.25,0.255,0.26,0.265])
ok=np.ones((len(ys)-1),bool)
for re in np.arange(S[0]-r,S[-1]+r+1e-9,0.1):
    for im in np.arange(0,r+1e-9,0.1):
        e=re+1j*im
        if np.abs(S-e).min()<=r:
            Ls=np.array([L(e,y) for y in ys]); s=np.diff(Ls)/np.diff(ys)/2/np.pi
            n+=1
            ok&=np.abs(s-1)<1e-3
print(n,"energies; slope 2pi on the intervals",[(ys[i],ys[i+1]) for i in range(len(ys)-1) if ok[i]])
# explicit: asymptotics y_2: slope 4 pi branch is 4 pi y + log|c2|, y_2 = (ell - log 0.2)/2pi
for e in (S[0]-r, S[0]-r+0.5j, S[-1]+r):
    ell=L(e,0.27)-2*np.pi*0.27; L0=green_avg(pot,e,0.0,nx=512,nit=100)[1]
    print("e=",e,"y_+=",(L0-ell)/2/np.pi,"y_2=",(ell-np.log(0.2))/2/np.pi)
