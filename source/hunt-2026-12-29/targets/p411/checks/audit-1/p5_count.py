"""P5: (3.10) #{k<|j|<=2k : {j w} in J} <= C (k|J| + k^{1/101}) and (3.1),(3.5) in the finite-gap model."""
import numpy as np
from fractions import Fraction
from p2_identities import Model
def cf(a):
    x=0.0
    for t in reversed(a): x=1.0/(t+x)
    return x
rng=np.random.default_rng(0)
for a,name in (([1]*40,"golden"),([1,1,8,1,1,1,12,1,1,2]+[1]*30,"larger a_k"),([1,1,2,1,1,40,1,1,1,1,60]+[1]*30,"a_k up to 60")):
    w=cf(a); worst=0
    for kap in (1,3,10,30,100,300,1000,3000,10000):
        j=np.concatenate([np.arange(kap+1,2*kap+1),-np.arange(kap+1,2*kap+1)])
        f=np.sort((j*w)%1.0)
        for L in (1e-4,1e-3,1e-2,0.1,0.5):
            c=max(np.searchsorted(f,x+L)-np.searchsorted(f,x) for x in np.concatenate([f,rng.random(200)]) )
            worst=max(worst,c/(kap*L+kap**(1/101)))
    print(name,"w=%.6f"%w," max ratio count/(k|J|+k^{1/101}) = %.2f"%worst)
# (3.5): max over the gap of l against |G|^{1/2}; (3.1)
for lam in (1.2,1.5,2.0):
    p,q=34,55; M=Model(lam,p,q); pinv=pow(p,-1,q); r=[]; r1=[]
    for jb in range(q-1):
        a,b=M.B[jb,1],M.B[jb+1,0]
        if b-a<1e-12: continue
        xs=a+(b-a)*np.linspace(0.02,0.98,25)
        l=max(M.w(complex(x,0)).real-np.log(lam) for x in xs)
        r.append(l/np.sqrt(b-a)); k=((jb+1)*pinv)%q; k=min(k,q-k); r1.append((b-a)*lam**(k/2))
    xs=np.linspace(M.B[-1,1],M.B[-1,1]+1,20)[1:]
    ro=max((M.w(complex(x,0)).real-np.log(lam))/np.sqrt(x-M.B[-1,1]) for x in xs)
    print("lam",lam," max l/|G|^{1/2} over gaps: %.3f"%max(r)," outside: %.3f"%ro,"  max |G_k| lam^{|k|/2}: %.3f"%max(r1))
