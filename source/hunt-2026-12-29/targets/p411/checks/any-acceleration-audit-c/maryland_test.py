"""Sanity check: Maryland model v=lam*tan(pi x) (NOT bounded analytic).  The local eigenvalue e(t) of the site 0 is monotone and analytic in a large disc;
 no crossing of e(t) with eigenvalues of the half boxes on the real axis, but the number of eigenvalues below e(t) changes, through the poles of v.
 So the conclusion of Section 10 is false there, and the only step of the proof that fails is Lemma 10.3 (n constant between zeros) / boundedness of v."""
import numpy as np
om=(np.sqrt(5)-1)/2; lam=2.5; K=60; x=0.137
def H(t,a,b):
    k=np.arange(a,b+1); v=lam*np.tan(np.pi*(x+t+k*om)); return np.diag(v)+np.diag(np.ones(b-a),1)+np.diag(np.ones(b-a),-1)
def local(t):
    w,U=np.linalg.eigh(H(t,-K,K)); i=int(np.argmax(np.abs(U[K]))); return w[i],abs(U[K,i])
ts=np.linspace(0,0.1,2001); e=[];ph=[];nL=[];nR=[];mind=[]
for t in ts:
    a,b=local(t); e.append(a);ph.append(b)
    wl=np.linalg.eigvalsh(H(t,-K,-1)); wr=np.linalg.eigvalsh(H(t,1,K)); nL.append(np.sum(wl<a)); nR.append(np.sum(wr<a)); mind.append(min(np.min(abs(wl-a)),np.min(abs(wr-a))))
e=np.array(e); print('e(0)=%.6f e(0.1)=%.6f monotone:%s  min|phi(0)|=%.3f'%(e[0],e[-1],np.all(np.diff(e)>0),min(ph)))
# polynomial fit of e on [0,0.1]: analytic function of a large disc -> exponentially small residual
from numpy.polynomial import chebyshev as Ch
for d in (4,8,12): 
    c=Ch.chebfit(2*ts/0.1-1,e,d); print('degree',d,'max residual',np.max(abs(Ch.chebval(2*ts/0.1-1,c)-e)))
print('n_L: %d -> %d, n_R: %d -> %d, expected change of each about K*0.1=%.1f; min distance of e(t) to the half-box spectra: %.2e'%(nL[0],nL[-1],nR[0],nR[-1],K*0.1,min(mind)))
# number of jumps through infinity
k=np.arange(1,K+1); f=lambda t:np.floor(x+t+0.5+np.concatenate([k,-k])*om)
print('sites whose v passes a pole for t in (0,0.1): ',int(np.sum(f(0.1)-f(0))))
