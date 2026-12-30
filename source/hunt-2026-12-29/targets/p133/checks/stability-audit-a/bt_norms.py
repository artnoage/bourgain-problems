# Test (not proof) of the T-uniformity of (B3) and (B5) on h = sum c_m k^m e^{-a k^2} (m odd), for which e^{is d^2} is explicit.
# e^{is d^2}[k^m e^{-ak^2}] = D^{-1/2} e^{-ak^2/D} sum_j m!/(j!(m-2j)!) (is/D)^j (k/D)^{m-2j},  D=1+4ias.
import numpy as np
from math import factorial
from numpy.polynomial import polynomial as P
N=8; rng=np.random.default_rng(1)
kp=np.concatenate([np.linspace(0,1e-4,20)[1:],np.geomspace(1.0001e-4,14,6000)]); K=np.concatenate([-kp[::-1],[0.0],kp])
trap=lambda f: np.sum((f[1:]+f[:-1])/2*np.diff(K))
def evolve(c,a,s):
    D=1+4j*a*s; out=np.zeros(len(c),complex)
    for m,cm in enumerate(c):
        if cm!=0:
            for j in range(m//2+1): out[m-2*j]+=cm*factorial(m)/(factorial(j)*factorial(m-2*j))*(1j*s/D)**j/D**(m-2*j)
    return out/np.sqrt(D),a/D
def derivs(c,a):
    r=[]; p=np.array(c,complex); g=np.exp(-a*K**2)
    for b in range(N+1):
        r.append(P.polyval(K,p)*g); p=P.polyadd(P.polyder(p) if len(p)>1 else np.zeros(1),P.polymul([0,-2*a],p))
    return r
def om(T): return np.sqrt(K**2+1/T)/(1+K**2)
def BT(d,T): return sum(np.sqrt(trap(np.abs(om(T)**(-(N-b))*d[b])**2)) for b in range(N+1))
print('T | max ratio (B5), s=+-1/T | max ratio (B3) over b,k')
for T in (1,1.5,2,4,10,100,1e3,1e4,1e5):
    r5=r3=0
    for trial in range(150):
        a=float(np.exp(rng.uniform(np.log(0.5),np.log(3*T+0.6)))) if trial%2 else float(T*np.exp(rng.uniform(-1.5,1.5))); q=int(rng.integers(0,6)); c=np.zeros(2*q+2+6,complex)
        for m in range(1,len(c),2):
            if m>=2*q+1: c[m]=(rng.normal()+1j*rng.normal())*a**(m/2)
        d=derivs(c,a); n0=BT(d,T)
        for s in (1/T,-1/T):
            c2,a2=evolve(c,a,s); r5=max(r5,BT(derivs(c2,a2),T)/n0)
        r3=max(r3,max(np.max(np.abs(d[b])*om(T)**(-(N-b-0.5))) for b in range(N))/n0)
    print('%.0e | %.3f | %.3f'%(T,r5,r3))
