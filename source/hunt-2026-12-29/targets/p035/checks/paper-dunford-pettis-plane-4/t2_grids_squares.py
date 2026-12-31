"""(a) one-third grids of [R] Lemma 2', [P] 2.1.  (b) (4.1), (4.2) of [P]: exact law for one point, random and extremal sigma."""
import numpy as np
from fractions import Fraction as Fr
import math, random
random.seed(5); rng=np.random.default_rng(5)
# (a) exact arithmetic
def inI(a,b,i,shift):           # is [a,b] in one closed interval of length 2^-i of the grid (shift 0: G0, 1: G1)
    h=Fr(1,2**i) if i>=0 else Fr(2**(-i)); s=Fr((-1)**(i%2),3)*h if shift else Fr(0)
    k=math.floor((a-s)/h); return any(s+m*h<=a and b<=s+(m+1)*h for m in (k-1,k,k+1))
bad=0
for _ in range(20000):
    n=random.randint(1,2000); a=Fr(random.randint(-5000,5000),n); L=Fr(random.randint(1,400),random.randint(1,2000)); b=a+L
    i=-60
    while (Fr(1,2**i) if i>=0 else Fr(2**(-i)))>=6*L: i+=1
    h=Fr(1,2**i) if i>=0 else Fr(2**(-i)); assert 3*L<=h<6*L
    bad+=not(inI(a,b,i,0) or inI(a,b,i,1))
nest=0
for i in range(-6,7):
    h=Fr(2)**(-i); H=h; s=Fr((-1)**(i%2),3)*h; h2=h/2; s2=Fr((-1)**((i+1)%2),3)*h2
    for k in range(-5,6): nest+=((s+k*h-s2)/h2).denominator!=1
print('one-third grids: not contained',bad,' not nested',nest)
# (b) sigma = min over cones (Lipschitz 1/20), grid with uniform shift; maximal squares computed exactly via corners is not enough, so
#     use min over square of a function min_j (a_j + |x-z_j|/20) = min_j (a_j + dist(z_j,P)/20)
def distsq(z,x0,y0,l):
    dx=np.maximum(np.maximum(x0-z[:,0],z[:,0]-(x0+l)),0); dy=np.maximum(np.maximum(y0-z[:,1],z[:,1]-(y0+l)),0); return np.hypot(dx,dy)
def test(z,a,x,ntrial,r0):
    us=np.array([.01,.02,.05,.1,.125]); cnt=np.zeros(len(us)); ratios=[]; sizes=set()
    sig=lambda p:(a+np.hypot(*(z-p).T)/20).min()
    s=sig(x)
    for _ in range(ntrial):
        g=rng.random(2)*2.0**r0
        for r in range(r0,-60,-1):
            l=2.0**r; c=np.floor((x-g)/l)*l+g
            if (a+distsq(z,c[0],c[1],l)/20).min()>=l: break
        ratios.append(s/l); sizes.add(r); d=min(x[0]-c[0],c[0]+l-x[0],x[1]-c[1],c[1]+l-x[1])/l; cnt+=d<=us
    return cnt/ntrial/us,min(ratios),max(ratios),len(sizes)
worst=np.zeros(5); lo=9; hi=0; ms=0
for t in range(60):
    m=rng.integers(1,6); z=rng.random((m,2))*4; a=rng.random(m)*rng.choice([.01,.1,.5]); x=rng.random(2)*4
    f,l,h,n=test(z,a,x,3000,3); worst=np.maximum(worst,f); lo=min(lo,l); hi=max(hi,h); ms=max(ms,n)
print('sigma/l in [%.3f,%.3f] (claim [1,3]); number of sizes for one x <= %d; max P(dist<=u l)/u = %s (claim 8)'%(lo,hi,ms,np.round(worst,2)))
