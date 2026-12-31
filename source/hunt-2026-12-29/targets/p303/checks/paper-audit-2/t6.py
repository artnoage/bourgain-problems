# as t5.py, smaller lambda, higher precision; run in parallel
from ycal import *
import numpy as np, time, sys
from multiprocessing import Pool
np.set_printoptions(linewidth=200, precision=8)
PREC=int(sys.argv[1]) if len(sys.argv)>1 else 640
def job(arg):
    setprec(PREC)
    ey,pars=arg
    rng=np.random.default_rng(5)
    G=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)); H=(G+G.conj().T)/2
    H=[[acb(H[i,j].real,H[i,j].imag) for j in range(4)] for i in range(4)]
    a,v1,v2,tau,T00=[arb(x) for x in pars]
    e=arb(ey)
    T=normal_T(-1,v1,v2,tau,T00,(arb(0),arb(0)),(-e*v2,e*v1))
    C0=coin(a,T)
    cf0=quartic(C0,acb(1)); r4=-cf0[3]/cf0[4]-3; lam=abs(complex(r4-1))
    cf1=quartic(C0,(I*arb('1e-60')).exp())
    dc=sum((complex((cf1[i]-cf0[i])*arb('1e60')) for i in range(5)))
    R=lam/14; rho='%.3e'%(R**3*abs(complex(cf0[4]))*lam/abs(dc))
    t0=time.time()
    try:
        t=arb(rho)*arb('1e-4')
        C=expiH(C0,H,t)
        Y,F,c,sh=Ycal(C,rho,n=96,ret=True,eta=0.3,nh=1500,nq=150)
        Yh=tonp(Y*(1/t**3))
    except Exception as ex:
        return ey,'ERR '+repr(ex)
    ev=np.linalg.eigvalsh((Yh+Yh.conj().T)/2)
    ab=sorted(ev,key=lambda x:-abs(x))
    return ey,'|r4-1|=%.4g rho %s nonherm %.1e posdef %.3g time %.0f\n   eig(Y/t^3): %s\n   mu2/mu1 %.5g  mu3/mu1 %.5g  mu4/mu1 %.3g  (mu3/mu1)/lam^2 = %.6g  |mu1|*lam = %.5g'%(lam,rho,abs(Yh-Yh.conj().T).max(),F.posdef,time.time()-t0,ev,ab[1]/ab[0],ab[2]/ab[0],ab[3]/ab[0],ab[2]/ab[0]/lam**2,abs(ab[0])*lam)
if __name__=='__main__':
    pars=('0.6','0.8','0.6','0.7','0.5')
    if len(sys.argv)>2: pars=tuple(sys.argv[2].split(','))
    eys=['1e-2','3e-3','1e-3','3e-4','1e-4','3e-5','1e-5','1e-6']
    with Pool(8) as p:
        for r in p.imap(job,[(e,pars) for e in eys]):
            print('ey',*r); sys.stdout.flush()
