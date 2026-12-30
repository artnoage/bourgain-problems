import numpy as np
from walk import *
from t3 import expH
def setup(seed):
    rng=np.random.default_rng(seed); C0=norm1(haar(rng)); A=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)); H=(A+A.conj().T)/2; H-=np.trace(H)/4*np.eye(4)
    return C0,H
np.set_printoptions(linewidth=160)
for seed,t in ((150,0.765485229481701),(251,0.0008637678483682976),(142,0.07644102961693533)):
    C0,H=setup(seed)
    for dt in (-3e-3,-1e-3,-1e-4,0,1e-4,1e-3,3e-3):
        C=C0@expH(H,t+dt); cr=crit(C)
        print('seed',seed,'dt',dt)
        for w,X,Y,real,h in sorted(cr,key=lambda c: np.angle(c[0])%(2*np.pi)):
            if abs(np.log(abs(w)))<0.1: print('   th %.6f log|w| %.2e log|x| %.2e log|y| %.2e real %s h %.3e %.1e'%(np.angle(w)%(2*np.pi),np.log(abs(w)),np.log(abs(X*w**.5)),np.log(abs(Y*w**.5)),real,h.real,h.imag))
