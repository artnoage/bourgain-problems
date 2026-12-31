# (b) Lemma 2.4(b): the elementary inequalities; (c): (N1), (N3), (4.26), Xi_j. Grid tests in floating point: evidence only, no proof.
import numpy as np, math, random
from math import lgamma, log2, log, sqrt, floor
rng=np.random.default_rng(1)
# --- Lemma 2.4(b)
t=np.linspace(1e-6,1,200001); print("min (1-cos t)/t^2 on (0,1]:",((1-np.cos(t))/t**2).min(),">= 0.4")
T=rng.uniform(-4,4,10**6); d=rng.uniform(0,2,10**6); tp=rng.uniform(-1,1,10**6)*d
print("fact 1, min of lhs-rhs:",(1-np.cos(T+tp)-0.5*(1-np.cos(T))+0.5*d**2).min(),">= 0")
x=np.concatenate([np.linspace(1e-4,1,100001),np.linspace(1,200,400001)])
print("min (1-|sin x|/x)/min(1,x^2):",((1-np.abs(np.sin(x))/x)/np.minimum(1,x**2)).min(),">= 0.15")
b=np.linspace(1e-3,0.25,251)[:,None]; c=np.concatenate([np.linspace(-1.2,1.2,4801),np.linspace(-60,60,24001)])[None,:]  # c = b' L_1
with np.errstate(divide='ignore',invalid='ignore'):
    mean=1-np.where(np.abs(c)<1e-9,np.cos(b),(np.sin(b+c)-np.sin(b))/np.where(np.abs(c)<1e-9,1,c))
q=mean/b**2; i=np.unravel_index(q.argmin(),q.shape)
print("(2.mean) min of mean(1-cos(b+sb'))/b^2 =",q.min(),"at b=",b[i[0],0],"b'L_1=",c[0,i[1]],">= 0.009")
print("sqrt(6000)=",sqrt(6000),"<=80; 1/0.0006=",1/0.0006,"<=1700; 1700^(1/4)=",1700**.25,"<=7")
# --- Section 3 numbers, Step 6
def r_(j): return max(5,floor(0.5*log2(j+1)+1e-12))
def beta(j): return 2**(r_(j)+1)
J=200000; s=[0]; 
for j in range(J): s.append(s[-1]+2*beta(j)+1)
ok=all((j+1)**.5<=beta(j)<=64*(j+1)**.5 and 129*j<=s[j]<=129*j**1.5+1e-6 for j in range(1,J)); print("(N1) for j <",J,":",ok)
worst=0
for j in list(range(1,3000))+random.sample(range(3000,J),3000):
    lam=log2(j+1); th=1/(4*lam)
    lo,hi=0,j                       # smallest j' with s_{j'+1} > (1-th) s_j
    while lo<hi:
        mid=(lo+hi)//2
        if s[mid+1]>(1-th)*s[j]: hi=mid
        else: lo=mid+1
    worst=max(worst,2**((lam**2-log2(lo+1)**2)/8))
print("(N3) largest rho_{j'}/rho_j found:",worst,"<= 2^(5/8) =",2**.625)
first=None
for j in range(1,J):
    lam=log2(j+1); n0=2*s[j]+1; tn=n0/(4*lam)
    good=tn>=10 and 2*beta(j)<=0.4*tn
    if not good: first=j
print("(4.26) holds for all j in (",first,",",J,")")
bad=[lam for lam in np.arange(46.3,3000,0.1) for R in [floor(lam/2)+1] if (R-1)*R/2+lgamma(R+1)/log(2)+R*(log2(lam)-lam)>-lam**2/4]
print("log2 Xi_j <= -lambda^2/4 for lambda in [46.3,3000):",not bad,"; condition lambda/4 >= 1/2+2log2(lambda) at 46.3:",46.3/4>=.5+2*log2(46.3))
