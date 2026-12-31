# coins with an A_2 point close to a symmetric A_3^- point: orders and signs of the eigenvalues of the leading term of Y
from ycal import *
import numpy as np, time, sys
np.set_printoptions(linewidth=200, precision=8)
ctx.prec = 330
def cluster(C):
    cf=quartic(C,acb(1)); r4=-cf[3]/cf[4]-3
    # cubic coefficient of X^2 disc at X=1: value cf4 (X-1)^3 (X-r4)
    return complex(r4)
def Yhat(C0, H, rho, tfac, n=96, **kw):
    out=[]
    for sg in (1,):
        t=arb(rho)*arb(tfac)*sg
        C=expiH(C0,H,t)
        Y,F,c,sh=Ycal(C,rho,n=n,ret=True,**kw)
        out.append(tonp(Y*(1/t**3)))
    return out[0],F,c
rng=np.random.default_rng(5)
G=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)); H=(G+G.conj().T)/2
H=[[acb(H[i,j].real,H[i,j].imag) for j in range(4)] for i in range(4)]
a=arb('0.6'); v1,v2,tau,T00=arb('0.8'),arb('0.6'),arb('0.7'),arb('0.5')
prev=None
for k,ey in enumerate(('0.2','0.1','0.05','0.025','0.0125','0.00625')):
    e=arb(ey)
    T=normal_T(-1,v1,v2,tau,T00,(arb(0),arb(0)),(-e*v2,e*v1))
    C0=coin(a,T)
    r4=cluster(C0); lam=abs(r4-1)
    # choose rho: small zeros radius about lam/12 ; disc ~ s*c0 + cf4 (1-r4)(X-1)^3
    cf0=quartic(C0,acb(1)); cf1=quartic(C0,(I*arb('1e-20')).exp())
    dc=sum((complex((cf1[i]-cf0[i])*arb('1e20')) for i in range(5)))
    R=lam/14
    rho=R**3*abs(complex(cf0[4]))*lam/abs(dc)
    rho='%.3e'%rho
    t0=time.time()
    try:
        Yh,F,c=Yhat(C0,H,rho,'1e-4')
    except Exception as ex:
        print(ey,'ERR',repr(ex)); continue
    ev=np.linalg.eigvalsh((Yh+Yh.conj().T)/2)
    # normalisation: remove delta-scale by the largest eigenvalue
    ab=sorted(ev,key=lambda x:-abs(x))
    print('ey',ey,'|r4-1|=%.4g'%lam,'rho',rho,'closure %.1e'%F.closure,'nonherm %.1e'%abs(Yh-Yh.conj().T).max(),'posdef %.3g'%F.posdef)
    print('   eigenvalues of Y/t^3:',ev)
    print('   ratios mu2/mu1, mu3/mu1, mu4/mu1:',[x/ab[0] for x in ab[1:]], ' (mu3/mu1)/lam^2 = %.5g'%(ab[2]/ab[0]/lam**2),'time %.0f'%(time.time()-t0))
    sys.stdout.flush()
