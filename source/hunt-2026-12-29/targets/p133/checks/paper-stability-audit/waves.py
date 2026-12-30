import numpy as np
from jost import *
def gl(a,b,np_,n):
    x,w=np.polynomial.legendre.leggauss(n); e=np.linspace(a,b,np_+1); X=[];W=[]
    for i in range(np_):
        h=(e[i+1]-e[i])/2; X.append(h*x+(e[i]+e[i+1])/2); W.append(h*w)
    return np.concatenate(X),np.concatenate(W)
class Waves:
    """p_s, q_s on y-grid (y>=0) times k-grid (k>0); nodes and weights"""
    def __init__(s,L=14,ny=28,K=16,nk=24,n=20,kedges=None,yedges=None):
        y1,w1=gl(0,Y0,1,n)
        if yedges is None: y2,w2=gl(Y0,L,ny,n)
        else:
            t=[gl(yedges[i],yedges[i+1],1,n) for i in range(len(yedges)-1)]; y2=np.concatenate([a for a,b in t]); w2=np.concatenate([b for a,b in t])
        if kedges is None: k,wk=gl(0,K,nk,n)
        else:
            t=[gl(kedges[i],kedges[i+1],1,n) for i in range(len(kedges)-1)]; k=np.concatenate([a for a,b in t]); wk=np.concatenate([b for a,b in t])
        s.y=np.concatenate([y1,y2]); s.wy=np.concatenate([w1,w2]); s.k=k; s.wk=wk
        # phases need a fine grid for unwrapping
        kk=np.concatenate([[0.0],k]); order=np.argsort(kk); kk=kk[order]
        S=series(kk); te,V=inner(S,y1); P=phases(kk,V[0]); s.P=P; s.kk=kk
        f1,f1d,f3,f3d=eval_series(S,y2)
        F1=np.concatenate([V[1:,0:2].transpose(1,0,2),f1],axis=1); F3=np.concatenate([V[1:,4:6].transpose(1,0,2).real,f3],axis=1)
        s.p={};s.q={};s.d={};s.c={};s.p0={}
        for sg in '+-':
            D,d,c=P[sg]; c=c.real
            th=np.imag(np.exp(1j*d)*F1)+c*F3
            s.p[sg]=th[0][:,1:]; s.q[sg]=th[1][:,1:]; s.d[sg]=d[1:]; s.c[sg]=c[1:]; s.p0[sg]=th[0][:,0]
    def F(s,f):   # f = dict sigma-> values of the even/odd part on y>0
        out={}
        for sg in '+-':
            g=f[sg]*s.wy; out[sg]=2*(g@s.p[sg]-np.conj(g)@s.q[sg])
        return out
    def G(s,h):
        return {sg:(s.p[sg]@(s.wk*h[sg])+s.q[sg]@(s.wk*np.conj(h[sg])))/np.pi for sg in '+-'}
