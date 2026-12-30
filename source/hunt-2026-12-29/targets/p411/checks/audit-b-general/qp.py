"""Toolkit: Lyapunov functions w, W (Re W = ell), a, theta_pm for h_v = Delta + v(x+n omega)."""
import numpy as np
from scipy.linalg import eigh_tridiagonal, eigvalsh_tridiagonal
TWOPI=2*np.pi
GOLD=(np.sqrt(5)-1)/2

class Pot:
    """v(z)=sum_k c_k e^{2 pi i k z}, real on R"""
    def __init__(self,coefs):   # dict k->c_k for k>=0 ; c_{-k}=conj
        self.c={}
        for k,c in coefs.items():
            self.c[k]=complex(c)
            if k!=0: self.c[-k]=complex(np.conj(c))
    def __call__(self,z):
        z=np.asarray(z,dtype=complex)
        s=np.zeros_like(z)
        for k,c in self.c.items(): s=s+c*np.exp(2j*np.pi*k*z)
        return s
    def d(self,z):
        z=np.asarray(z,dtype=complex)
        s=np.zeros_like(z)
        for k,c in self.c.items(): s=s+2j*np.pi*k*c*np.exp(2j*np.pi*k*z)
        return s
    def real(self,x): return self(x).real

def tau_iter(v,om,e,z,nit):
    """tau(z)=b/a on the direction expanded in the past; tau(z)=1/(T(z-om)-tau(z-om))"""
    t=np.zeros_like(z,dtype=complex)
    for j in range(nit,0,-1):
        t=1.0/(e-v(z-j*om)-t)
    return t

def w_phase0(v,om,e,K=2048,nit=2000):
    """w(e)=int log(e-v(x)-tau(x))dx for Im e>0 (UH at real phases)."""
    x=np.arange(K)/K
    z=x.astype(complex)
    t=tau_iter(v,om,e,z,nit)
    g=e-v(z)-t
    ph=np.unwrap(np.angle(g))
    return np.mean(np.log(np.abs(g)))+1j*np.mean(ph), (ph[-1]+np.angle(g[0]/g[-1])-ph[0])/TWOPI

def Wfun(v,om,e,y,K=1024,nit=200):
    """W(e)=int log(-g(z) e^{2 pi i z})dx on Im z=y where slope is 2 pi"""
    x=np.arange(K)/K
    z=x+1j*y
    t=tau_iter(v,om,e,z,nit)
    g=-(e-v(z)-t)*np.exp(2j*np.pi*z)
    ph=np.unwrap(np.angle(g))
    wind=(ph[-1]+np.angle(g[0]/g[-1])-ph[0])/TWOPI
    return np.mean(np.log(np.abs(g)))+1j*np.mean(ph), wind

def thetas(v,om,e,y,K=1024,nit0=4000,nit=200):
    w,wi=w_phase0(v,om,e,K,nit0)
    W,w1=Wfun(v,om,e,y,K,nit)
    Wb,w2=Wfun(v,om,np.conj(e),y,K,nit)
    Ws=np.conj(Wb)
    return (1j/TWOPI)*(w-W), -(1j/TWOPI)*(w-Ws), (wi,w1,w2)

def box_eigs(v,om,x,n1,n2,vecs=False):
    n=np.arange(n1,n2+1)
    d=v.real(x+n*om)
    o=np.ones(len(n)-1)
    if vecs: return eigh_tridiagonal(d,o)
    return eigvalsh_tridiagonal(d,o)

def det_ratio_newton(v,om,e,z,n1,n2):
    """P_{[n1,n2]}(z,e)/P'(z): scaled recursion for determinant of e-h and its z-derivative"""
    p0,p1=1.0+0j,0j     # p1: previous one
    d0,d1=0j,0j
    for n in range(n1,n2+1):
        T=e-v(z+n*om); Td=-v.d(z+n*om)
        p=T*p0-p1; d=Td*p0+T*d0-d1
        p1,p0=p0,p; d1,d0=d0,d
        s=abs(p0)+abs(p1)
        p0/=s;p1/=s;d0/=s;d1/=s
    return p0/d0

def newton_zero(v,om,e,z0,n1,n2,it=60):
    z=complex(z0)
    for _ in range(it):
        st=det_ratio_newton(v,om,e,z,n1,n2)
        if abs(st)>0.02: st*=0.02/abs(st)
        z-=st
        if abs(st)<1e-15: break
    return z,abs(st)
