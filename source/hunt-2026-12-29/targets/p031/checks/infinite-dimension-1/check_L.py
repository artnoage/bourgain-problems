"""Floating point look at (L1), (L2) of Lemma 4 (not a proof) and an exact check of a short proof of (5.2)."""
import numpy as np
from fractions import Fraction as F
eta=1/6; J=26
r=[4.0**(-j) for j in range(1,J+1)]
def pt(d):                      # point of the unit circle at distance d from 1, given by its angle
    return 2*np.arcsin(d/2)
zt=np.array([pt(x) for x in r]); yt=np.array([pt(2*x) for x in r])
def one_minus(t):               # 1-e^{it}, accurate for small t
    return -2j*np.sin(t/2)*np.exp(1j*t/2)
def psi(j,t):
    a=eta*r[j]
    return one_minus(t)/one_minus(zt[j])*(a/(a+one_minus(t-zt[j])))**2
t=np.concatenate([np.logspace(-14,np.log10(np.pi),400001),-np.logspace(-14,np.log10(np.pi),400001)])
S=sum(abs(psi(j,t)) for j in range(J))
print('sup of the sum in (L1), sampled:',S.max(),' bound 4/27+2 =',4/27+2)
a=max(sum(abs(psi(i,zt[j])) for i in range(J) if i!=j) for j in range(J))
b=max(sum(abs(psi(i,yt[j])) for i in range(J)) for j in range(J))
print('(L2):',a,b,' bound 4/27 =',4/27,' 8/27 < 1/3:',F(8,27)<F(1,3))
# (5.2) with constant 2: J f=(f,f#), S(g1,g2)=F_n*g1+z^n (F_n*(z g2))(1/z); basis check
for n in range(1,200):
    for j in range(n):
        first=1-F(j,n)                      # coefficient of z^j in F_n*z^j
        i=n-1-j                             # f# = z^i, z f# = z^{i+1}
        second=(1-F(i+1,n)) if i+1<n else F(0)   # F_n*(z^{i+1}), then z^{i+1} -> z^{n-i-1}=z^j
        assert n-(i+1)==j and first+second==1
print('(5.2), short proof: SJ = id for n < 200')
