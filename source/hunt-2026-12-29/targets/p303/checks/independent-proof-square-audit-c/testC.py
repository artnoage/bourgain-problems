# Test C: Proposition 6.3 on exact models (no truncation).  I(t)=int_{-d1}^{d1} N^* N ds, R = T^#(t) I(t)/(2 pi) T(t)
import numpy as np, sys, mpmath as mp
from numpy.linalg import inv, norm
def H(A): return np.conj(np.swapaxes(A,-1,-2))
def rel(a,b): return norm(a-b)/max(norm(b),1e-300)
class ExactModel:
    """V,F constant in t ; d_j(t)=d_j+dd_j t ; polynomials in (s,t)"""
    def __init__(self,seed,case,kind,scale=0.6,big=1.0):
        rng=np.random.default_rng(seed); self.case=case
        def rm(n,m): return (rng.standard_normal((n,m))+1j*rng.standard_normal((n,m)))/np.sqrt(2)*scale
        def herm(n): X=rm(n,n); return (X+H(X))/2
        Q,_=np.linalg.qr(rm(4,4)); self.F0=Q[:,2:]; self.V0=Q[:,:2]@(np.eye(2)+0.5*rm(2,2))
        if kind=='saddle': self.d=np.array([-0.8,-1.1],complex)*big; self.dd=np.array([0.3,-0.2],complex); ph=1
        else: self.d=np.array([0.8j,1.1j])*big; self.dd=np.array([0.3j,-0.2j]); ph=1j
        X=rm(4,4); self.M0=0.8*np.eye(4)+X@H(X)*0.5+1j*herm(4)
        self.Mreg={(0,0):self.M0,(1,0):rm(4,4),(0,1):rm(4,4),(2,0):rm(4,4),(1,1):rm(4,4),(0,2):rm(4,4)}
        self.X=[]
        for m in range(2):
            X={(0,0):ph*herm(4),(1,0):ph*herm(4),(0,1):ph*herm(4)}
            if case==2:
                PF=self.F0@H(self.F0); X[(0,0)]=X[(0,0)]-PF@X[(0,0)]@PF
            self.X.append(X)
        self.a=[{},{}]
        for m in range(2):
            uu=np.outer(self.V0[:,m],np.conj(self.V0[:,m]))
            self.a[m][(0,0)]=self.d[m]*uu; self.a[m][(0,1)]=self.dd[m]*uu
            for (i,j),A in self.X[m].items():
                self.a[m][(i+1,j)]=self.a[m].get((i+1,j),0)+A
                if m==1: self.a[m][(i,j+1)]=self.a[m].get((i,j+1),0)-A
    def T(self,t):
        MF=self.M0@self.F0+t*self.Mreg[(0,1)]@self.F0+t*t*self.Mreg[(0,2)]@self.F0
        return np.hstack([self.V0,MF])
    def N(self,s,t,l1,l2):
        s=np.asarray(s,complex)[...,None,None]; l1=np.asarray(l1)[...,None,None]; l2=np.asarray(l2)[...,None,None]
        M=0
        for (i,j),A in self.Mreg.items(): M=M+(s**i*t**j)*A
        for (i,j),A in self.a[0].items(): M=M+l1*(s**i*t**j)*A
        for (i,j),A in self.a[1].items(): M=M+l2*(s**i*t**j)*A
        return inv(M)
    def Ns(self,s,t,m1,m2): return H(self.N(np.conj(s),np.conj(t),np.conj(m1),np.conj(m2)))
GX,GW=np.polynomial.legendre.leggauss(40)
def panels(pts):
    xs=[];ws=[]
    for a,b in zip(pts[:-1],pts[1:]): xs.append((a+b)/2+(b-a)/2*GX); ws.append((b-a)/2*GW)
    return np.concatenate(xs),np.concatenate(ws)
def Iint(m,t,d1):
    """real t>0. substitution s = +- e^y near 0, t -+ e^y near t"""
    tot=np.zeros((4,4),complex); lt=np.log(t)
    pr=lambda n:np.linspace(0,1,n)
    # s<0 : s=-e^y, y from -inf to log d1
    y,w=panels(np.concatenate([np.linspace(lt-45,lt-6,14),np.linspace(lt-6,np.log(d1),14)[1:]])); s=-np.exp(y)
    N=m.N(s,t,y+1j*np.pi,np.log(t-s)+1j*np.pi); tot+=np.tensordot(w*np.exp(y),H(N)@N,axes=(0,0))
    # 0<s<t : logit
    x,w=panels(np.concatenate([np.linspace(-45,-6,14),np.linspace(-6,6,8)[1:],np.linspace(6,45,14)[1:]])); lx=-np.logaddexp(0,-x); l1x=-np.logaddexp(0,x)
    N=m.N(t*np.exp(lx),t,lt+lx,lt+l1x+1j*np.pi); tot+=np.tensordot(w*np.exp(lx+l1x)*t,H(N)@N,axes=(0,0))
    # s>t : s=t+e^y
    y,w=panels(np.concatenate([np.linspace(lt-45,lt-6,14),np.linspace(lt-6,np.log(d1-t),14)[1:]])); s=t+np.exp(y)
    N=m.N(s,t,np.log(s),y+0j); tot+=np.tensordot(w*np.exp(y),H(N)@N,axes=(0,0))
    return tot
XX,WW=panels(np.concatenate([np.linspace(-45,-6,12),np.linspace(-6,6,8)[1:],np.linspace(6,45,12)[1:]]))
LX=-np.logaddexp(0,-XX); L1X=-np.logaddexp(0,XX); XI=np.exp(LX); WT=WW*np.exp(LX+L1X)
def DeltaT(m,t,L):
    """T^# Delta(t,L) T"""
    tp=2j*np.pi; ip=1j*np.pi; l1=L+LX; l2=L+L1X; s=t*XI; T=m.T(t); Ts=H(m.T(np.conj(t)))
    g=lambda A,B: m.N(s,t,l1+A*tp,l2+ip+B*tp)@T
    gs=lambda a,b: Ts@m.Ns(s,t,l1+a*tp,l2-ip+b*tp)
    g10=g(1,0); s01=gs(0,1)
    S=(gs(1,1)-s01)@(g(1,1)-g10)-(s01-gs(0,0))@(g10-g(0,0))
    return np.tensordot(WT,S,axes=(0,0))*t/(2*np.pi)
def Rs(m,t,d1):
    T=m.T(t); return H(T)@Iint(m,t,d1)@T/(2*np.pi)
