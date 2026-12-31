# check of the constants S12, S22 against a real coin: mu2/mu1 in the limit lambda -> 0
from ycal import *
import numpy as np
ctx.prec=640
S12,S22=-0.000311229105360,0.007138725438391
for pars in (('0.6','0.8','0.6','0.7','0.5'),('0.45','0.5','-0.9','-1.1','0.3')):
    a,v1,v2,tau,T00=[arb(x) for x in pars]
    e=arb('1e-7')
    T=normal_T(-1,v1,v2,tau,T00,(arb(0),arb(0)),(-e*v2,e*v1))
    C0=coin(a,T)
    cf0=quartic(C0,acb(1)); r4=-cf0[3]/cf0[4]-3; lam=abs(complex(r4-1))
    cf1=quartic(C0,(I*arb('1e-60')).exp())
    dc=sum((complex((cf1[i]-cf0[i])*arb('1e60')) for i in range(5)))
    R=lam/14; rho='%.3e'%(R**3*abs(complex(cf0[4]))*lam/abs(dc))
    rng=np.random.default_rng(5)
    G=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)); H=(G+G.conj().T)/2
    H=[[acb(H[i,j].real,H[i,j].imag) for j in range(4)] for i in range(4)]
    t=arb(rho)*arb('1e-4')
    Y,F,c,sh=Ycal(expiH(C0,H,t),rho,n=96,ret=True,eta=0.3,nh=1500,nq=150)
    Yh=tonp(Y*(1/t**3)); ev=np.linalg.eigvalsh((Yh+Yh.conj().T)/2); ab=sorted(ev,key=lambda x:-abs(x))
    # prediction
    h=tonp(F.h(acb(0)))
    aa=float(a); b=np.sqrt(1-aa*aa); phi=np.array([aa,aa,b,b])/np.sqrt(2)
    P=np.outer(phi,phi); Q=np.eye(4)-P
    w,U=np.linalg.eigh(Q); B=U[:,1:]                       # basis of phi^perp
    N0=B@np.linalg.inv(B.T@h@B)@B.T
    row=phi@(np.eye(4)-h@N0)
    iota=np.array([[0,1,0,0],[1,0,0,0],[0,0,0,1],[0,0,1,0]],float)
    f0=(row+row@iota)/2; f1=(row-row@iota)/2/np.pi
    n0,n1=np.linalg.norm(f0),np.linalg.norm(f1)
    ev2=np.linalg.eigvalsh(np.array([[0,S12*n0*n1],[S12*n0*n1,S22*n1*n1]])); ev2=sorted(ev2,key=lambda x:-abs(x))
    # direction check: the range of Y at leading order is spanned by f0^*, f1^*
    V=np.linalg.eigh((Yh+Yh.conj().T)/2)[1]; lead=[V[:,k] for k in np.argsort(-abs(ev))[:2]]
    span=np.array([f0.conj()/n0,f1.conj()/n1]).T; Pj=span@span.conj().T
    print(pars,'posdef',F.posdef,'mu2/mu1 computed %.9f predicted %.9f'%(ab[1]/ab[0],ev2[1]/ev2[0]),' |f0|,|f1|',n0,n1,' angle defects',[np.linalg.norm(x-Pj@x) for x in lead])
