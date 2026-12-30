from qp import *
import ctypes,os
from scipy.interpolate import CubicSpline
lib=ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),'libids.so'))
dp=np.ctypeslib.ndpointer(dtype=np.float64,flags='C_CONTIGUOUS')
lib.ids_L.argtypes=[dp,ctypes.c_long,dp,ctypes.c_long,dp,dp]; lib.ids_L.restype=None
lib.strip.argtypes=[dp,dp,ctypes.c_long,ctypes.c_double,ctypes.c_long,dp]; lib.strip.restype=None
class M2:
    def __init__(self,v,om,y0,n=1000000,ns=2000,R=1.2,seed=1,box=1000,x0=0.1234):
        self.v=v;self.om=om;self.n=n
        self.arr=np.ascontiguousarray(v.real((x0+np.arange(n)*om)%1.0))
        rng=np.random.default_rng(seed); E=[]
        while sum(len(e) for e in E)<ns: E.append(box_eigs(v,om,rng.random(),0,box-1))
        self.xs=np.sort(np.concatenate(E)); self.lo=self.xs[0]-R; self.hi=self.xs[-1]+R
        g=np.linspace(self.lo,self.hi,500); W=np.array([Wfun(v,om,e,y0,512,150)[0] for e in g])
        self.a=CubicSpline(g,np.unwrap(W.imag)/TWOPI); self.ell=CubicSpline(g,W.real)
        self.Nx,self.Lx=self.NL(self.xs)
    def NL(self,e):
        e=np.ascontiguousarray(e,dtype=float); N=np.empty(len(e)); L=np.empty(len(e))
        lib.ids_L(self.arr,self.n,e,len(e),N,L); return N,L
    def l(self,e,L): return np.maximum(L-self.ell(e),0)
def strip(r,rt,eps,nmu):
    out=np.zeros(3); lib.strip(np.ascontiguousarray(r),np.ascontiguousarray(rt),len(r),eps,nmu,out); return out
def data(m1,m2,E):
    x=m1.xs; s=E-x; ok=(s>m2.lo)&(s<m2.hi)
    x=x[ok];s=s[ok]; n=len(m1.xs)
    if len(x)==0: return n,None
    N2,L2=m2.NL(s); l2=m2.l(s,L2)
    return n,(m1.Nx[ok],m1.a(x),N2,m2.a(s),l2,x)
def flat2(m1,m2,E,epss,ltolmin=3e-5):
    n,d=data(m1,m2,E); res=[]
    for eps in epss:
        if d is None: res.append((0,0,0,0,0)); continue
        N1,a1,N2,a2,l2,x=d; k=l2<=max(eps,ltolmin)
        b=(0,0,0,0,0)
        if k.sum()>0:
            nmu=int(min(max(200,1.0/eps),20000))
            for sg in (1,-1):
                for st in (1,-1):
                    o=strip(sg*(N1[k]-1)/2+a1[k],st*(N2[k]-1)/2+a2[k],eps,nmu)
                    if o[0]/n>b[0]: b=(o[0]/n,o[1],o[2],sg,st)
        res.append(b)
    return res
