# T1a: Lemma 10.2 exact (integer identities), T1b: (10.1) quadrature, minimal wedge
import numpy as np, itertools, math, sys
from fractions import Fraction
w1=math.sqrt(2)-1; w2=math.sqrt(3)-1
# T1a
for L in (1,2):
    r=np.arange(-2*L,2*L+1)
    W=np.array(list(itertools.product(r,repeat=4)),dtype=np.int64)
    W=W[W[:,0]!=0]                     # (m1,l1,m2,l2), m1!=0
    m1,l1,m2,l2=W.T
    n=len(W); viol=0; zero=0; mn=1e9; both=0
    for i in range(n):
        a0=m1[i]*m2-m2[i]*m1; a1=-(m1[i]*l2-l2[i]*m1); a2=-(l1[i]*m2-m2[i]*l1); a3=l1[i]*l2-l2[i]*l1
        assert max(abs(a0).max(),abs(a1).max(),abs(a2).max(),abs(a3).max())<=8*L*L
        z=(a0==0)&(a1==0)&(a2==0)&(a3==0)
        hor=(m2[i]==0)&(l2[i]==0)&(m2==0)&(l2==0)
        # proportional over Q: all 2x2 minors vanish
        prop=np.ones(n,bool)
        for (x,y) in itertools.combinations(range(4),2):
            prop&=(W[i,x]*W[:,y]==W[i,y]*W[:,x])
        viol+=np.count_nonzero(z&~(hor|prop)); zero+=np.count_nonzero(z); both+=np.count_nonzero((hor|prop)&~z)
        val=np.abs(a0*w1*w2+a1*w1+a2*w2+a3); mn=min(mn,val[~z].min())
    print(f"L={L}: vectors {n}, pairs with zero wedge {zero}, violations of the dichotomy {viol}, (dichotomy but wedge!=0) {both}, min nonzero |wedge| {mn:.3e}, (8L^2)^-3={ (8*L*L)**-3.:.3e}, (8L^2)^-5={(8*L*L)**-5.:.3e}")
# T1b: (10.1)
worst=0
N=20001; y=(np.arange(N)+0.5)/N
for a in itertools.product(range(-3,4),repeat=4):
    if a==(0,0,0,0): continue
    a0,a1,a2,a3=a
    for eps in (0.25,0.1,0.03,0.01,0.001):
        s=a0*y+a1; t=a2*y+a3
        with np.errstate(divide='ignore',invalid='ignore'):
            lo=np.where(s!=0,(-t-eps)/s,0); hi=np.where(s!=0,(-t+eps)/s,0)
        A=np.minimum(lo,hi); B=np.maximum(lo,hi)
        m=np.where(np.abs(s)>1e-14,np.clip(np.minimum(B,1)-np.maximum(A,0),0,1),np.where(np.abs(t)<eps,1.0,0.0))
        worst=max(worst,m.mean()/(4*eps*(1+math.log(1/eps))))
print("max ratio measure/(4 eps(1+log 1/eps)) over |a_i|<=3:",worst)
