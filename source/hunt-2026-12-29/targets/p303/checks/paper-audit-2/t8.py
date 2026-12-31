from ycal import *
import numpy as np, sys
from multiprocessing import Pool
NTH=192
S12,S22=-0.000311229105360,0.007138725438391
def job(arg):
    pars,ee,tf,prec,nh,seed=arg
    setprec(prec)
    a,v1,v2,tau,T00=[arb(x) for x in pars]
    e=arb(ee)
    T=normal_T(-1,v1,v2,tau,T00,(arb(0),arb(0)),(-e*v2,e*v1))
    C0=coin(a,T)
    cf0=quartic(C0,acb(1)); r4=-cf0[3]/cf0[4]-3; lam=abs(complex(r4-1))
    cf1=quartic(C0,(I*arb('1e-60')).exp())
    dc=sum((complex((cf1[i]-cf0[i])*arb('1e60')) for i in range(5)))
    R=lam/14; rho='%.3e'%(R**3*abs(complex(cf0[4]))*lam/abs(dc))
    rng=np.random.default_rng(seed)
    G=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)); H=(G+G.conj().T)/2
    H=[[acb(H[i,j].real,H[i,j].imag) for j in range(4)] for i in range(4)]
    t=arb(rho)*arb(tf)
    try: Y,F,c,sh=Ycal(expiH(C0,H,t),rho,n=NTH,ret=True,eta=0.3,nh=nh,nq=150)
    except Exception as ex: return arg,repr(ex)
    Yh=tonp(Y*(1/t**3)); ev=np.linalg.eigvalsh((Yh+Yh.conj().T)/2); ab=sorted(ev,key=lambda x:-abs(x))
    h=tonp(F.h(acb(0)))
    aa=float(a); b=np.sqrt(1-aa*aa); phi=np.array([aa,aa,b,b])/np.sqrt(2)
    P=np.outer(phi,phi); Q=np.eye(4)-P
    w,U=np.linalg.eigh(Q); B=U[:,1:]
    N0=B@np.linalg.inv(B.T@h@B)@B.T
    row=phi@(np.eye(4)-h@N0)
    iota=np.array([[0,1,0,0],[1,0,0,0],[0,0,0,1],[0,0,1,0]],float)
    f0=(row+row@iota)/2; f1=(row-row@iota)/2/np.pi
    n0,n1=np.linalg.norm(f0),np.linalg.norm(f1)
    ev2=np.linalg.eigvalsh(np.array([[0,S12*n0*n1],[S12*n0*n1,S22*n1*n1]])); ev2=sorted(ev2,key=lambda x:-abs(x))
    return arg,'posdef %.4f closure %.0e lam %.3g mu2/mu1 %.8f predicted %.8f mu3/mu1/lam^2 %.5g mu4/mu1 %.1e |f0| %.6f |f1| %.6f rho %s'%(F.posdef,F.closure,lam,ab[1]/ab[0],ev2[1]/ev2[0],ab[2]/ab[0]/lam**2,ab[3]/ab[0],n0,n1,rho)
if __name__=='__main__':
    p1=('0.6','0.8','0.6','0.7','0.5')
    p2=('0.45','0.5','-0.9','-1.1','0.3')
    L=[(p1,'1e-5','1e-4',640,1500,5),(p1,'1e-6','1e-4',640,1500,5),(p1,'1e-7','1e-4',640,1500,5),(p1,'1e-8','1e-4',900,2400,7),(p1,'1e-9','1e-4',900,2400,5),(p2,'1e-7','1e-4',640,1500,5),(p2,'1e-8','1e-4',900,2400,7),(p2,'1e-9','1e-4',900,2400,5)]
    with Pool(8) as p:
        for r in p.imap(job,L): print(r[0],r[1]); sys.stdout.flush()
