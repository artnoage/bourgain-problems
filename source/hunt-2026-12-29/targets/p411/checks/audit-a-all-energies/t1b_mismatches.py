"""The few cases of t1 in which the symmetric difference quotient (t=1e-5) differs from <Psi,h'Psi> by more than 1e-3
(relative): look at kappa(x), at the resonance responsible, and at the quotient for other t."""
import numpy as np
from scipy.linalg import eigh_tridiagonal
om=(np.sqrt(5)-1)/2; tau=1.01
src=open('t1_oneparticle.py').read().split("rng=np.random.default_rng(1)")[0]
exec(src)
rng=np.random.default_rng(1)
for lam in (1.3,2.0,4.0):
    L=250; k=0
    for i in range(400):
        x=rng.random()
        r=label(x,lam,L); r2=label(x+0.5,lam,L)
        if r is None or r2 is None: continue
        E,psi,n=r; slope=(psi**2*(-4*np.pi*lam*np.sin(2*np.pi*(x+n*om)))).sum()
        def dq(t,L=L):
            a=label(x+t,lam,L); b=label(x-t,lam,L)
            return (a[0]-b[0])/(2*t)
        d=dq(1e-5)
        if abs(slope-d)>=1e-3*max(1,abs(slope)):
            m=np.arange(-4000,4001); q=dist(2*x-m*om); j=np.argmin(q*(1+abs(m))**tau); near=m[np.argsort(q)[:1]][0]
            print("lam %.1f x=%.6f slope %.6f dq(1e-5) %.6f dq(1e-6) %.6f dq(1e-7) %.6f kappa(x)=%.2e at m=%d, ||2x-m om||=%.2e"%(lam,x,slope,d,dq(1e-6),dq(1e-7),kappa(x),m[j],q[j]),flush=True)
            k+=1
    print("lambda",lam,"mismatches",k,flush=True)
