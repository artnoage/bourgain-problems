# q=5, psi_1, psi_2 carried by one sheet: sum over gamma in Gamma(5) only.
# e^{(1-delta)t} sum_{gamma in Gamma(q)} int f1(gamma g a_t) f2(g) dg  versus  BR(f1) BR*(f2) / (|G_q| kappa_*)
import numpy as np, io, contextlib, sys
from ps import *
from count import words
q=int(sys.argv[1]) if len(sys.argv)>1 else 5
beta=lambda u: np.where(np.abs(u)<1,(1-u*u)**3,0.)
c1,d1,r1=1.0,-0.9,0.6; c2,d2,r2=1.2,0.4,0.7
X1=lambda y: np.exp(-(y+1.0)**2/18)*(1+0.3*np.sin(y))
X2=lambda x: np.exp(-(x-1.5)**2/14)*(1+0.2*np.cos(x))
Psi1=lambda y,c,d: X1(y)*beta((c-c1)/r1)*beta((d-d1)/r1)*(1+0.4*c*d)
Psi2=lambda x,c,d: X2(x)*beta((c-c2)/r2)*beta((d-d2)/r2)*(1+0.3*c-0.2*d)
m=14
gl,gw=np.polynomial.legendre.leggauss(m)
CS,CC,DD=np.meshgrid(c1+r1*gl,c2+r2*gl,d2+r2*gl,indexing='ij')
W=((r1*gw)[:,None,None]*(r2*gw)[None,:,None]*(r2*gw)[None,None,:]).ravel()
CS,CC,DD=CS.ravel(),CC.ravel(),DD.ravel()
nG=len([1 for A_ in range(q) for B_ in range(q) for C_ in range(q) for D_ in range(q) if (A_*D_-B_*C_)%q==1])
tmax=36
aw,bw,cw,dw,_=words(np.exp(tmax/2)*3.2)
def term(A_,B_,C_,D_,t):
    A_,B_,C_,D_=[z[:,None].astype(float) for z in (A_,B_,C_,D_)]
    e=np.exp(t/2)
    x=-D_/C_+CS/(C_*CC*e); jac=1/(np.abs(C_)*CC*e)
    ds=np.exp(-t)*CS*DD/CC-C_/(CC*e)
    ok=np.abs(ds-d1)<r1
    ys=A_/C_-DD/(e*C_*np.where(ok,ds,1.))
    return np.sum(np.where(ok,Psi1(ys,CS,ds),0.)*Psi2(x,CC,DD)*jac@W)
def I(t,cong):
    tot=0.; n=0
    for sg in (1,-1):
        A_,B_,C_,D_=sg*aw,sg*bw,sg*cw,sg*dw
        lo=-(d1+r1)*(c2-r2)*np.exp(t/2)*0.9; hi=-(d1-r1)*(c2+r2)*np.exp(t/2)*1.1
        sel=(C_>=lo)&(C_<=hi)
        if cong: sel&=((A_-1)%q==0)&((D_-1)%q==0)&(B_%q==0)&(C_%q==0)
        idx=np.nonzero(sel)[0]; n+=len(idx)
        for k0 in range(0,len(idx),400):
            i=idx[k0:k0+400]; tot+=term(A_[i],B_[i],C_[i],D_[i],t)
    return tot*2/np.pi**2,n
g3,w3=np.polynomial.legendre.leggauss(60)
def BR(Psi,c0,d0,r,star):
    C,D=np.meshgrid(c0+r*g3,d0+r*g3,indexing='ij'); WW=r*r*w3[:,None]*w3[None,:]
    return 2/np.pi*sum(mu[p]*np.sum(Psi(allx[p],C,D)*(np.abs(C) if star else np.abs(D))**(2*delta-2)*WW) for p in range(len(allx)))
pred=BR(Psi1,c1,d1,r1,False)*BR(Psi2,c2,d2,r2,True)/kappa
print("|G_q| =",nG)
for t in [16,20,24,28,32,36]:
    v,n_=I(t,True); f=np.exp((1-delta)*t)
    print("t=%d  #gamma in Gamma(%d): %d   |G_q|*value/prediction = %.4f"%(t,q,n_,f*v*nG/pred))
