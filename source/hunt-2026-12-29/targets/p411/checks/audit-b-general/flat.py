"""Maximal nu-measure of {x in Sigma: l~(E-x)<=eps, |theta~(E-x)-beta-mu theta(x)|<=eps} over mu in [-1,1], beta, signs."""
from qp import *
from multiprocessing import Pool
from scipy.interpolate import CubicSpline
import sys,time

class Model:
    def __init__(self,v,om,y0,Nbig=8000,P=6,R=1.2,seed=0):
        self.v=v;self.om=om
        rng=np.random.default_rng(seed)
        E=[box_eigs(v,om,rng.random(),0,Nbig-1) for _ in range(P)]
        self.E=np.sort(np.concatenate(E)); self.tot=len(self.E)
        g=np.linspace(self.E[0]-R,self.E[-1]+R,600)
        W=[Wfun(v,om,e,y0,512,150)[0] for e in g]
        W=np.array(W); self.a=CubicSpline(g,np.unwrap(W.imag)/TWOPI); self.ell=CubicSpline(g,W.real)
        self.lo,self.hi=g[0],g[-1]
    def N(self,e): return np.searchsorted(self.E,e)/self.tot
    def L(self,e):
        e=np.atleast_1d(e); out=np.empty(len(e))
        for i in range(0,len(e),200):
            d=np.abs(e[i:i+200,None]-self.E[None,:]); d=np.maximum(d,1e-7)
            out[i:i+200]=np.mean(np.log(d),axis=1)
        return out
    def l(self,e):
        e=np.atleast_1d(e); return np.maximum(self.L(e)-self.ell(np.clip(e,self.lo,self.hi)),0)

def maxstrip(r,rt,eps,mus):
    best=(0,0,0)
    for mu in mus:
        t=np.sort(rt-mu*r)
        j=np.searchsorted(t,t+2*eps,side='right')-np.arange(len(t))
        i=int(np.argmax(j))
        if j[i]>best[0]: best=(int(j[i]),mu,t[i]+eps)
    return best

def flat(m1,m2,E,eps,n=2000,ltol=None):
    """nu_1-measure of the best X; m1 particle 1 (x), m2 particle 2 (E-x)"""
    st=max(1,m1.tot//n); x=m1.E[st//2::st]; n=len(x)
    s=E-x
    ok=(s>m2.lo)&(s<m2.hi)
    x=x[ok]; s=s[ok]
    if len(x)==0: return (0,0,0,0,0)
    lt=m2.l(s); keep=lt<=(ltol if ltol else max(eps,4e-3)); x=x[keep]; s=s[keep]
    if len(x)==0: return (0,0,0,0,0)
    N1=m1.N(x);N2=m2.N(s);a1=m1.a(x);a2=m2.a(s)
    dm=min(eps,0.02)
    mus=np.arange(-1,1+dm/2,dm)
    res=(0,0,0,0,0)
    for sg in (1,-1):
        for sgt in (1,-1):
            b=maxstrip(sg*(N1-1)/2+a1,sgt*(N2-1)/2+a2,eps,mus)
            if b[0]/n>res[0]: res=(b[0]/n,b[1],b[2],sg,sgt)
    return res
