"""Local decay of the linear flow: || G[e^{-i tau(1+k^2)}h] ||_{L^2(|y|<Y0)} for h ~ k^n at k=0; Lemma 5.3 gives O(tau^{-(n+2)/2}) for odd n. Evidence only.
The two phases e^{-i tau}, e^{+i tau} beat with period pi, so the maximum over tau_0<=tau<tau_0+pi is taken."""
import numpy as np, sys
from waves import *
nk=1100; K=5.5
k,wk=gl(0,K,nk,16); kk=np.concatenate([[0.0],k]); S=series(kk)
yp=np.linspace(0,Y0*0.999,61)
te,V=inner(S,yp); P=phases(kk,V[0]); p={};q={}
for s in '+-':
    D,dl,c=P[s]; F1=V[:,0:2].transpose(1,0,2); F3=V[:,4:6].transpose(1,0,2).real
    th=np.imag(np.exp(1j*dl)*F1)+c.real*F3; p[s]=th[0][:,1:]; q[s]=th[1][:,1:]
dy=yp[1]; w=np.full(61,dy); w[0]=w[-1]=dy/2
for n in (1,3,5,7,9):
    h=k**n*np.exp(-k*k); old=None; out=[]
    for tau in (15.,30.,60.,120.):
        v=0
        for tt in tau+np.arange(8)*np.pi/8:
            v1=0
            for s in '+-':
                H=h*np.exp(-1j*tt*(1+k*k)); g=(p[s]@(wk*H)+q[s]@(wk*np.conj(H)))/np.pi; v1+=2*np.sum(w*np.abs(g)**2)
            v=max(v,v1**.5)
        out.append('%.3e'%v+('' if old is None else ' (rate %.3f)'%(np.log2(old/v)))); old=v
    print('n=%d predicted rate %.1f :'%(n,(n+2)/2),'  '.join(out),flush=True)
