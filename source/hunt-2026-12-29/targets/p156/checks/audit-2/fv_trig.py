# For a real trigonometric polynomial v the Moebius map in (10.1) must be affine (v:C->C is onto), with derivative -1 at a fixed point,
# so F_v != {} iff v-c0 is odd about a point p (c0 = mean), and then F_v = {2p-2x* : v(x*)=c0}.  Scan omega for random trig polynomials
import numpy as np
rng=np.random.default_rng(5)
Y=(np.arange(0,1,1/997)+0.000321)%1
def mk(co,si,c0=0): return lambda x: c0+sum(a*np.cos(2*np.pi*(k+1)*x)+b*np.sin(2*np.pi*(k+1)*x) for k,(a,b) in enumerate(zip(co,si)))
def minosc(v,oms,xs):
    best=(9,None,None)
    X=xs[:,None]
    fx=v(X)
    A=v(X+Y)-fx
    for om in oms:
        B=v(X+om-Y)-fx
        t=np.arctan2(A+B,A*B)   # projective angle of 1/A+1/B
        # projective oscillation: use doubled angle
        c=np.exp(2j*t); m=np.abs(c-c[:,:1]).max(axis=1)
        i=m.argmin()
        if m[i]<best[0]: best=(m[i],om,xs[i])
    return best
xs=np.arange(0,1,1/400); oms=np.arange(0,1,1/400)
for name,v in (("cos",mk([1],[0])),("random deg 3",mk(rng.normal(size=3),rng.normal(size=3))),("random deg 2",mk(rng.normal(size=2),rng.normal(size=2))),("odd deg 2 (example)",mk([0,0],[1,.8]))):
    print(name,"min projective oscillation %.4g at om=%s x*=%s"%minosc(v,oms,xs))
