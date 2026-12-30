"""Step 3 of A.2: the two estimates which transfer (6.2) from F to F_delta, for a fat Cantor set (stage 9) and a random point c0 of F.
omega(r) is replaced by the actual value m(r) of the mean deviation for F; the test is of the two inequalities
  |F_d cap [c-r,c+r]|/2r >= |F cap [c-r,c+r]|/2r - alpha/2r,
  mean_{[c-r,c+r]} |h_d*-h*(c)| <= mean |h*-h*(c)| + (2r)^{-1/2} pi^2 alpha^{1/2}."""
import numpy as np
np.seterr(all='ignore')
from test_A2 import fat_cantor,inter_shift,meas,hstar
rng=np.random.default_rng(5)
F=fat_cantor(9)
# random point of F
L=np.array([v-u for u,v in F]); k=rng.choice(len(F),p=L/L.sum()); c=F[k][0]+rng.random()*L[k]
hc=hstar(F,np.array([c]))[0]
def nodes(I,J,a,b):
    pts=sorted({a,b}|{p for t in I+J for p in t if a<p<b})
    gl,gw=np.polynomial.legendre.leggauss(6); X=[];Wt=[]
    for l,r in zip(pts[:-1],pts[1:]):
        m=(l+r)/2;h=(r-l)/2;e=np.concatenate([[0.0],h*2.0**(-np.arange(0,30)[::-1])])
        for p,q in zip(e[:-1],e[1:]):
            X+= [l+(p+q)/2+(q-p)/2*gl, r-(p+q)/2-(q-p)/2*gl]; Wt+=[(q-p)/2*gw]*2
    return np.concatenate(X),np.concatenate(Wt)
def measin(I,a,b): return sum(max(0,min(v,b)-max(u,a)) for u,v in I)
print("|F|=%.4f, c=%.5f, Im h*(c)/pi=%.4f"%(meas(F),c,hc.imag/np.pi))
bad=0
for d in (0,1e-6,1e-5,1e-4,1e-3):
    J=inter_shift(F,d) if d else F
    al=max(0,meas(F)-meas(J))
    for r in (0.3,0.03,0.003,0.0003):
        x,w=nodes(F,J,c-r,c+r)
        h0=hstar(F,x);h1=hstar(J,x);ok=np.isfinite(h0)&np.isfinite(h1)
        m0=np.sum((w*np.abs(h0-hc))[ok])/(2*r); m1=np.sum((w*np.abs(h1-hc))[ok])/(2*r)
        d0=measin(F,c-r,c+r)/(2*r); d1=measin(J,c-r,c+r)/(2*r)
        b1=m0+np.pi**2*np.sqrt(al/(2*r)); b2=d0-al/(2*r)
        good=(m1<=b1+1e-9) and (d1>=b2-1e-9); bad+=not good
        print("delta=%7.1e alpha=%.2e r=%6.4f: density %.4f (>= %.4f), mean deviation %.4f (<= %.4f) %s"%(d,al,r,d1,b2,m1,b1,"ok" if good else "FAIL"))
print("violations:",bad)
