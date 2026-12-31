"""R along the path of Lemma 5.5 near its end: convergence to the eigenvalues of R(C_flat)"""
import numpy as np
from path55 import *
from Rnum import Rnum
rng=np.random.default_rng(9)
done=set()
while len(done)<2:
    C0=haar(rng); x,y=coords(C0); P=Phi(x,y); side=P>1
    if side in done or abs(P-1)<.1: continue
    done.add(side); a=int(np.argmin(x)); xs=np.full(3,1/9); xs[a]=-2/9
    E1,N0,E2=dephase(C0); sg=max((1,-1),key=lambda t:-np.abs(Npm(Bmat(x,y),t)-N0).max())
    print("start Phi=%.3f"%P,"eigenvalues at start",np.round(np.linalg.eigvalsh(Rnum(C0,150)),4))
    for k in (.5,.8,.9,.97,.99,.997,.999,1.0):
        X=(1-k)*x+k*xs; Y=(1-k)*y; ph=Phi(X,Y); W=(X/ph,Y/ph)
        if k<1:
            r,_=radial(*W); eps=min(.5*(r-1),.5*(1-k)) if side else .5*(1-k); t=1+(eps if side else -eps)
        else: t=1
        C=E1@Npm(Bmat(t*W[0],t*W[1]),sg)@E2
        print("  k=%.3f Phi-1=%+.1e eigenvalues"%(k,t-1),np.round(np.linalg.eigvalsh(Rnum(C,150)),4))
