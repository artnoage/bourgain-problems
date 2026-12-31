"""Second derivation of (34.11): if dist(b+l0 t, 2 pi Z) <= eps on a set of t in [0,1] of measure >= 3/4, |b| <= 1/4,
then |b| <= 4.3 eps.   Brute force: for given (b,l0) the smallest such eps is the 3/4-quantile of dist(b+l0 t,2 pi Z)."""
import numpy as np
rng=np.random.default_rng(0)
t=(np.arange(20000)+0.5)/20000
worst=0
def quant(b,l0):
    x=b+l0*t; d=np.abs((x+np.pi)%(2*np.pi)-np.pi)
    return np.partition(d,int(0.75*len(d))-1)[int(0.75*len(d))-1]
for b in [1/4,0.2,0.1,0.03,0.01,1e-3]:
    for l0 in np.concatenate([np.linspace(-3*b,3*b,241),np.linspace(-1,1,201),np.linspace(-60,60,2401),rng.uniform(-1e4,1e4,200)]):
        e=quant(b,l0)
        if abs(b)/e>worst: worst=abs(b)/e; arg=(b,l0/b)
print("max |b|/eps =",worst,"at (b, l0/b) =",arg,"  (exact extremal value 5/3; claimed 4.3)")
# constants of the second derivation
import math
eps=math.pi+math.sqrt(6); print("eps <= %.4f eta^(1/4);  4.3 eps <= %.3f eta^(1/4) (<= 25)"%(eps,4.3*eps))
q=0.25
coef=0.75-q/math.pi; rhs=2+2*q/math.pi; print("l0 <= %.4f eps for eps<1/4 ; |b|+l0 <= %.4f < pi"%(rhs/coef,0.25+rhs/coef*q))
# second derivation of (a): min over f0^2 of max(0.2(1-f0^2),0.4 f0^2)
f=np.linspace(0,1,100001); print("(a) constant:",np.min(np.maximum(0.2*(1-f),0.4*f))," = 2/15 =",2/15)
# 1-cos t >= 0.4 min(|t|,1)^2 on [0,pi]
tt=np.linspace(1e-6,np.pi,200001); print("min (1-cos t)/min(t,1)^2 on (0,pi] =",np.min((1-np.cos(tt))/np.minimum(tt,1)**2))
# 1-cos t >= (2/pi^2) t^2 on [-pi,pi]
print("min (1-cos t)/t^2 =",np.min((1-np.cos(tt))/tt**2)," 2/pi^2 =",2/np.pi**2)
