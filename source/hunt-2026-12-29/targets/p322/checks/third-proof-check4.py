# floating point illustration of Proposition 16 (NOT part of the proof): double well, lambda=0.3
import numpy as np, math
from mpmath import mp, matrix, eigsy, mpf
mp.dps=60
lam=mpf('0.3')
for a in (12,):
    for b in (5,10,15,20,25,30):
        n=2*a+b; V=[1]*a+[-1]*b+[1]*a
        H=matrix(n,n)
        for i in range(n):
            H[i,i]=lam*V[i]
            if i+1<n: H[i,i+1]=1; H[i+1,i]=1
        ev=eigsy(H,eigvals_only=True); ev=sorted([ev[i] for i in range(n)])
        e=ev[-1]; al=mp.acosh((e+lam)/2); gap=ev[-1]-ev[-2]
        print(a,b,"e=",mp.nstr(e,8),"alpha=",mp.nstr(al,6),"log2=",0.693147,"gap=",mp.nstr(gap,5),"gap*exp(alpha b)=",mp.nstr(gap*mp.exp(al*b),6),"gap*2^b=",mp.nstr(gap*2**b,5))
