"""Step 2 and 3 of Example 15: (11.4), (11.5), idempotence of E(n), (11.7) (combinatorial part), r_i(n), sum M_i(s).
w_s is evaluated exactly with Fractions; e_{hh'} in double precision."""
from fractions import Fraction as Fr
from math import floor, prod, sqrt
import itertools

def w(s,n):
    n=abs(n)
    if s==0: return Fr(1) if n in (0,1) else Fr(0)
    a,b,c = 2**(s-1),2**s,2**(s+1)
    if n<=a or n>=c: return Fr(0)
    return Fr(n-a,b-a) if n<=b else Fr(c-n,c-b)
def Vh(s,n):
    if s<0: return Fr(0)
    n=abs(n)
    return 2*max(Fr(0),1-Fr(n,2**(s+1)))-max(Fr(0),1-Fr(n,2**s))
def mh(h): return 1 if h<=0 else 2**(h//4)
def block(h,j): return (j*mh(h),(j+1)*mh(h)-1)
def w_sig(sig,n): return Vh(sig[1],n)-Vh(sig[0]-1,n)
def wt_sig(sig,n): return Vh(sig[1]+1,n)-Vh(sig[0]-2,n)

# (11.4),(11.5), w_0+..+w_s = V_s
for n in range(0,300):
    assert sum(w(s,n) for s in range(0,12))==1
    for s in range(0,9):
        assert sum(w(r,n) for r in range(0,s+1))==Vh(s,n)
    for h in (0,3,4,7,8,11,12):
        tot=Fr(0)
        for j in range(0,14):
            sig=block(h,j)
            a=w_sig(sig,n); b=wt_sig(sig,n)
            assert a==sum(w(s,n) for s in range(sig[0],sig[1]+1))
            assert b==sum(w(s,n) for s in range(max(0,sig[0]-1),sig[1]+2))
            assert a*b==a and 0<=a<=1 and 0<=b<=1
            if 2**sig[0]<=n<=2**sig[1]: assert a==1 and b==1
            tot+=a
        assert tot==1
print("(11.4), (11.5), V_s: ok for n<300")

# number of sigma' with w_sigma*w~_sigma' not identically 0 (support in dyadic indices): compare with (m_h+4)/m_h'+2 and ratios
worst=0
for h in range(-3,40):
    for h2 in range(-3,40):
        m,m2=mh(h),mh(h2)
        assert m/m2 <= 2*2**(abs(h-h2)/4)+1e-12
        for j in range(0,3+ (m2//m if m2>m else 0)):
            s1,s2=block(h,j)
            # sigma' contains a number at distance <=2 from sigma
            lo,hi=max(0,s1-2),s2+2
            cnt=hi//m2-lo//m2+1
            assert cnt <= (m+4)/m2+2 <= 5*m/m2+2
print("count of the intervals sigma': ok")
C1=max(sum(72*2**(-abs(h-h2)/2)*(10*2**(abs(h-h2)/4)+2) for h2 in range(h-400,h+401)) for h in (0,5,40))
print("bound in (11.7): C_1 =",C1)

# exact support check: w_sigma(n) w~_sigma'(n) != 0 for some n => distance <=2
for h in (0,4,8):
    for h2 in (0,4,8):
        for j in range(0,4):
            for j2 in range(0,8):
                a,b=block(h,j),block(h2,j2)
                if a[1]>8 or b[1]>8: continue
                nz=any(w_sig(a,n)*wt_sig(b,n)!=0 for n in range(0,2**11))
                dist=min(abs(x-y) for x in range(a[0],a[1]+1) for y in range(b[0],b[1]+1))
                if nz: assert dist<=2
print("support statement before (11.7): ok")

# idempotence and row sums for P=(2,3,5) and a truncated range of h (the tails are geometric)
P=(2,3,5,7)
psi=lambda n: sum(1 for p in P if n%p)
S=lambda h,ps: 1/(1+2.0**h*ps)
u=lambda h,ps: sqrt(2.0**h*ps)*S(h,ps)
v=lambda h,ps: sqrt(2.0**h*ps)*S(h+1,ps)
Hr=range(-60,61)
mx=0; mxM=0
for n in list(range(1,64))+[210,420,105,1000,1023,1024,1025,3000]:
    ps=psi(n)
    # blocks that can be active at n
    act=[]
    s0=n.bit_length()-1
    for h in Hr:
        m=mh(h)
        for j in range(max(0,(s0-3)//m), (s0+3)//m+1):
            sig=block(h,j)
            a=float(w_sig(sig,n)); b=float(wt_sig(sig,n))
            if a or b: act.append((h,sig,a,b))
    tr=sum(v(h,ps)*b*u(h,ps)*a for h,sig,a,b in act)
    if ps: assert abs(tr-1)<1e-7,(n,tr)
    else: assert tr==0
    rs=sum(v(h,ps)*b for h,sig,a,b in act)
    assert rs<=21
    for h,sig,a,b in act:
        r=u(h,ps)*a*rs
        assert r<=21*min(1,2.0**(-h/2))+1e-12
        mx=max(mx,r)
print("trace identity (=> E^2=E), r_i(n)<=21 min(1,2^{-h/2}): ok; max r_i(n) =",mx)
# sum of v_{h'}: maximum over psi in [1,2)
import numpy as np
xs=np.linspace(1,2,2001)
print("max sum_h' v_h' =",max(sum(sqrt(x*2.0**p)/(1+2*x*2.0**p) for p in range(-60,60)) for x in xs)," <= 7; max sum min(x^.5,x^-.5) =",max(sum(min(sqrt(x*2.0**p),1/sqrt(x*2.0**p)) for p in range(-60,60)) for x in xs))
