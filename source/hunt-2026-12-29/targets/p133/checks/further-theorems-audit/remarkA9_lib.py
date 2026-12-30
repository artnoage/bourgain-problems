# Remark A.9: m2 -> oo with m1 fixed. Then eps_2 = 0 and t_2 = tau_2 is a free constant:
# E(eps1,0) = crit_{tau2} tau2*G(eps1, 1+tau2^-2),  G(eps,lam) = crit_f \int t1 [ |grad f|^2/2 + (lam+t1^-2) f^2/2 - f^3/3 ] dx,  t1 = sqrt2 + eps x1  (d=4)
# d/dtau2 (tau2 G(1+tau2^-2)) = G - 2 tau2^-2 * (1/2)\int t1 f^2 = 0.
import numpy as np
from scipy.sparse.linalg import LinearOperator, gmres
from scipy.optimize import brentq
from pde4b import U2, sincD2, b, Sig, c, cp
from math import pi, sqrt
def G(eps,lam,N=110,Lh=14.,G0=None):
    x=np.linspace(-Lh,Lh,N); h=x[1]-x[0]; m1=1/eps; r1=sqrt(2)*m1+x; t1=eps*r1
    D=sincD2(N,h)
    A1=-D+np.diag(.5*lam+(m1**2-.25)/r1**2); A2=-D+.5*lam*np.eye(N)
    e1,Q1=np.linalg.eigh(A1); e2,Q2=np.linalg.eigh(A2); E=e1[:,None]+e2[None,:]
    Ainv=lambda f: Q1@((Q1.T@f@Q2)/E)@Q2.T
    wt=1/np.sqrt(t1)[:,None]                       # g = sqrt(t1) f
    X1,X2=np.meshgrid(x,x,indexing='ij')
    g=U2(np.sqrt(X1**2+X2**2))/wt if G0 is None else G0
    sym=lambda v: .5*(v+v[:,::-1])                 # even in x2 kills the exact translation mode
    for it in range(30):
        F=sym(g-Ainv(wt*g*g))
        op=LinearOperator((N*N,N*N),matvec=lambda v: (lambda V: V-sym(Ainv(2*wt*g*V)))(v.reshape(N,N)).ravel())
        dg,info=gmres(op,F.ravel(),rtol=1e-11,atol=0,restart=80,maxiter=10)
        dg=sym(dg.reshape(N,N)); g=g-dg
        nr=np.max(np.abs(dg))/np.max(np.abs(g))
        if nr<2e-12: break
    P=np.sum(wt*g**3)*h*h; Q=np.sum(g*g)*h*h
    return P/6,Q,g,nr          # value of the functional at the critical point, \int t1 f^2 dx
def E1(eps):
    st={'g':None}
    def F(t2):
        Gv,Q,g,nr=G(eps,1+t2**-2,G0=st['g']); st['g']=g
        return Gv-Q/t2**2
    t2=brentq(F,1.38,1.45,xtol=1e-13)
    Gv,Q,g,nr=G(eps,1+t2**-2,G0=st['g'])
    return t2*Gv,t2,nr
