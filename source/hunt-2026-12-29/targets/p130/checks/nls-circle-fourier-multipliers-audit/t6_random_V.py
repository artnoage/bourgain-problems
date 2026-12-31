"""Test 6 (Comment 2). V_n independent, uniform on an interval of length l, |n|<=R.
min of |D| over all quadruples b<c,d<a with hg=|a-c||a-d|<=B0 (for the other ones |D|>=1, because |D0|>=2|a-c||a-d| and
the V-part is at most 2l).  e=2: D0=2hg is used exactly.  e>2: long double, R<=10^4 (for |n|>10^4 |D0|>=c_2|n|^{e-2} is large)."""
import numpy as np
rng=np.random.default_rng(2)
def dmin(e,l,R,V=None,cut=0):
    n=np.arange(-R,R+1)
    if V is None: V=rng.uniform(-l/2,l/2,size=n.size)
    B0=int(np.ceil((1+2*l)/2)); best=9e9
    P=np.abs(n).astype(np.longdouble)**np.longdouble(e)
    comb=lambda X,h,g: X[h+g:]+X[:-(h+g)]-X[g:len(X)-h]-X[h:len(X)-g]
    for h in range(1,B0+1):
        for g in range(1,B0//h+1):
            D0=2.0*h*g if e==2 else comb(P,h,g)
            D=np.abs(D0+comb(V,h,g))
            if cut: D=D[np.abs(n[:-(h+g)])>=cut]
            best=min(best,float(D.min()))
    return best
for l in (0.5,0.9,0.99,1.0,1.2,3.0):
    print('e=2   l',l,'bound 2-2l =',round(2-2*l,3),' inf over |n|<=R, R=10^3,10^4,10^5,10^6:',['%.3g'%dmin(2,l,R) for R in (10**3,10**4,10**5,10**6)],flush=True)
for l in (0.5,0.9,0.99,1.0,1.2,3.0):
    print('e=2.5 l',l,'bound 2-2l =',round(2-2*l,3),' inf over |n|<=10^4, four samples:',['%.3g'%dmin(2.5,l,10**4) for _ in range(4)],flush=True)
R=10**6; n=np.arange(-R,R+1); V=rng.uniform(-3,3,size=n.size)/np.log(2+np.abs(n))
print('e=2, V_n = 3 xi_n/log(2+|n|) (-> 0), one sample: inf over the quadruples with |b|>=R0, R0=0,10^2,10^3,10^4,10^5,5*10^5:',['%.4g'%dmin(2,6.0,R,V,c) for c in (0,10**2,10**3,10**4,10**5,5*10**5)])
