# q=1: e^{(1-delta)t} * sum_{gamma} int Phi_1(gamma g a_t) Phi_2(g) dg   versus  BR(Phi_1) BR*(Phi_2)/kappa_*
# Haar = (2/pi^2) dx dc dd  (x=g^+), chart [y,c,d] with y=g^- for Phi_1.
import numpy as np
from ps import *
from count import words
beta=lambda u: np.where(np.abs(u)<1,(1-u*u)**3,0.)
c1,d1,r1=1.0,-0.9,0.6     # Phi_1 support: c in 1+-.6, d in -.9+-.6
c2,d2,r2=1.2,0.4,0.7      # Phi_2 support
X1=lambda y: np.exp(-(y+1.0)**2/18)*(1+0.3*np.sin(y))
X2=lambda x: np.exp(-(x-1.5)**2/14)*(1+0.2*np.cos(x))
Psi1=lambda y,c,d: X1(y)*beta((c-c1)/r1)*beta((d-d1)/r1)*(1+0.4*c*d)
Psi2=lambda x,c,d: X2(x)*beta((c-c2)/r2)*beta((d-d2)/r2)*(1+0.3*c-0.2*d)
m=22
gl,gw=np.polynomial.legendre.leggauss(m)
cs=c1+r1*gl; wcs=r1*gw       # c* nodes
cc=c2+r2*gl; wc=r2*gw
dd=d2+r2*gl; wd=r2*gw
CS,CC,DD=np.meshgrid(cs,cc,dd,indexing='ij')
W=wcs[:,None,None]*wc[None,:,None]*wd[None,None,:]
def I(t):
    T=np.exp(t/2)*4.0
    a,b,c,d,l=[z.astype(float) for z in words(T)]
    tot=0.
    for sg in (1,-1):
        for A_,B_,C_,D_ in zip(sg*a,sg*b,sg*c,sg*d):
            # quick reject: d* ~ -e^{-t/2} C_/c must be near supp
            v=-np.exp(-t/2)*C_/np.array([c2-r2,c2+r2])
            if v.max()<d1-r1-0.05 or v.min()>d1+r1+0.05: continue
            x=-D_/C_+CS/(C_*CC*np.exp(t/2))
            jac=1/(abs(C_)*CC*np.exp(t/2))
            ds=np.exp(-t)*CS*DD/CC-np.exp(-t/2)*C_/CC
            with np.errstate(divide='ignore',invalid='ignore'):
                ys=A_/C_-np.exp(-t/2)*DD/(C_*ds)
            f=np.where(np.abs(ds-d1)<r1,Psi1(ys,CS,ds),0.)*Psi2(x,CC,DD)*jac
            tot+=np.sum(np.nan_to_num(f)*W)
    return tot*2/np.pi**2
muint=lambda f: np.sum(mu*f(allx))
g3,w3=np.polynomial.legendre.leggauss(60)
def BR(Psi,c0,d0,r,star):
    C,D=np.meshgrid(c0+r*g3,d0+r*g3,indexing='ij'); WW=r*r*w3[:,None]*w3[None,:]
    tot=0.
    for q in range(len(allx)):
        dens=(np.abs(C) if star else np.abs(D))**(2*delta-2)
        tot+=mu[q]*np.sum(Psi(allx[q],C,D)*dens*WW)
    return tot*2/np.pi
b1=BR(Psi1,c1,d1,r1,False); b2=BR(Psi2,c2,d2,r2,True)
pred=b1*b2/kappa
print("BR",b1,"BR*",b2,"prediction",pred)
for t in [8,10,12,14,16,18,20,22]:
    v=np.exp((1-delta)*t)*I(t); print("t=%d  value=%.6f ratio=%.4f"%(t,v,v/pred))
