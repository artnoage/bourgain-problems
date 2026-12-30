"""Prop. 5.3 with the REAL dependence structure Psi = P(t,phi_0(y0)) + a_1 phi_1(y1) (+ a_2 phi_2(y2)) on the orbit:
the gadget values phi_l(y_l) are sampled independently for the points y_l of (Z/N)^{m_l} only (not for all points of the orbit)."""
import numpy as np, time, sys
from chk_orbit2 import build
from chk_orbit3 import run
TP=2*np.pi
def psi(N,ms,a,rng):
    M=sum(ms); shape=(N,)*(1+M)
    U=rng.random((N,)*ms[0]); l=rng.random(N)
    P=TP*(U[None,...]+l.reshape((N,)+(1,)*ms[0]))
    Psi=P.reshape((N,)*(1+ms[0])+(1,)*(M-ms[0]))*np.ones(shape)
    pos=1+ms[0]
    for m,al in zip(ms[1:],a):
        ph=np.tanh(rng.standard_normal((N,)*m))
        Psi=Psi+al*ph.reshape((1,)*pos+(N,)*m+(1,)*(1+M-pos-m)); pos+=m
    return np.mod(Psi,TP).ravel()
if __name__=='__main__':
    rng=np.random.default_rng(11)
    for N,ms,a in ((5,(3,2),(.2,)),(5,(3,2),(.05,)),(5,(2,3),(.2,)),(5,(3,1,1),(.2,.1)),(7,(2,2),(.2,)),(7,(3,1),(.2,))):
        P=psi(N,ms,a,rng); n=len(P)
        for h in (.1,.03):
            B=build(N,sum(ms),P,N,h,30.,1/(N+1)); run('N=%d blocks %s a=%s h=%.2f'%(N,ms,a,h),[B],n,P)
